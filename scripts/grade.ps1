# Has one agent grade another agent's changelogs.
#
# Run from the repo root:
#   .\scripts\grade.ps1 -Agent claude -Grader codex
#   .\scripts\grade.ps1 -Agent antigravity -Grader claude -Cases "trustly-*"
#
# -Agent is whose changelogs to grade. -Grader is the agent that grades them.
# Use a different agent from the one that wrote the changelogs, so no model
# grades its own work.
#
# Each grade is saved to evals\results\<Agent>\grades\<case>.by-<Grader>.txt.
# The scorer then adds the verdicts to scores.md as the Auto review column.
# The grader can be wrong. Read its verdicts and record your own in Your review.

param(
    [Parameter(Mandatory)][ValidateSet("claude", "antigravity", "codex")][string]$Agent,
    [Parameter(Mandatory)][ValidateSet("claude", "antigravity", "codex")][string]$Grader,
    [string]$Cases = "*"
)

$ErrorActionPreference = "Stop"
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)  # send prompts to stdin as UTF-8
if ($Agent -eq $Grader) { Write-Warning "$Grader is grading its own work. Results are less trustworthy." }

$root = Split-Path -Parent $PSScriptRoot
$work = Join-Path $root "evals\work"
$answers = Join-Path $root "evals\answers"
$grades = Join-Path $root "evals\results\$Agent\grades"
$template = Get-Content -Raw (Join-Path $root "evals\grader-prompt.md")

$tools = Join-Path $root "tools"
if (($env:Path -split ";") -notcontains $tools) { $env:Path = "$env:Path;$tools" }
if (-not (Get-Command oasdiff -ErrorAction SilentlyContinue)) { throw "oasdiff not found. Run .\scripts\setup.ps1 first." }

New-Item -ItemType Directory -Force $grades | Out-Null
$folders = Get-ChildItem -Directory -Path $work -Filter $Cases | Where-Object { $_.Name -notlike ".*" }

Push-Location $work
try {
    foreach ($folder in $folders) {
        $c = $folder.Name
        if (-not (Test-Path "$c\changelog-$Agent.md")) { Write-Host "skip  $c (no changelog-$Agent.md)"; continue }
        $answer = Get-Content -Raw (Join-Path $answers "$c.json") | ConvertFrom-Json
        $intended = "$($answer.change) Expected section: $($answer.expect)."
        if ($answer.note) { $intended += " $($answer.note)" }
        # Windows PowerShell 5.1 turns a program's stderr output into errors, so
        # relax the error setting while external programs run.
        $ErrorActionPreference = "Continue"
        # Run oasdiff here and pass its output in, so the grader doesn't need
        # permission to run commands.
        # Include both commands: the skill runs both, and changelogs report on both.
        $changelogOut = (& oasdiff changelog "$c/before.yaml" "$c/after.yaml" --format text --color never 2>&1 | Out-String).Trim()
        $breakingOut = (& oasdiff breaking "$c/before.yaml" "$c/after.yaml" --format text --color never 2>&1 | Out-String).Trim()
        if (-not $breakingOut) { $breakingOut = "(no output)" }
        $oasdiffOut = "oasdiff changelog:`n$changelogOut`n`noasdiff breaking:`n$breakingOut"
        $oasdiffText = ($oasdiffOut -split "`r?`n" | ForEach-Object { "    $_" }) -join "`n"
        # Codex reads files with shell commands inside its read-only sandbox; the
        # other agents have their own file tools and shouldn't run commands.
        $fileAccess = if ($Grader -eq "codex") {
            "To read and search files, use read-only shell commands such as Get-Content and Select-String."
        } else {
            "Use your file-reading and search tools. Don't run shell commands."
        }
        $prompt = $template.Replace("{CASE}", $c).Replace("{AGENT}", $Agent).Replace("{INTENDED}", $intended).Replace("{OASDIFF}", $oasdiffText).Replace("{FILE_ACCESS}", $fileAccess)
        # Windows PowerShell 5.1 doesn't escape double quotes when it passes an
        # argument to a program, which splits the prompt. Use single quotes.
        $prompt = $prompt.Replace('"', "'")
        $out = Join-Path $grades "$c.by-$Grader.txt"
        $tmp = "$out.tmp"

        Write-Host "grade $c"
        if ($Grader -eq "claude") {
            claude -p $prompt --allowedTools "Read" "Grep" "Glob" 2>&1 | Out-File -Encoding utf8 $tmp
        } elseif ($Grader -eq "codex") {
            # Read-only sandbox; prompt on stdin; the final answer goes to $tmp, the session log to .log.
            $prompt | codex exec --skip-git-repo-check --sandbox read-only --output-last-message $tmp - 2>&1 | Out-File -Encoding utf8 "$out.log"
            if (-not (Test-Path $tmp)) { Get-Content "$out.log" | Out-File -Encoding utf8 $tmp }
        } else {
            # Antigravity soft-denies tools it needs permission for in -p mode and
            # names the allow rule on stderr, so keep stderr in the file.
            agy -p $prompt 2>&1 | Out-File -Encoding utf8 $tmp
        }
        $ErrorActionPreference = "Stop"
        $hit = Select-String -Path $tmp -Pattern "^VERDICT:\s*(pass|minor|fail)\b" | Select-Object -First 1
        if ($hit) {
            # Only a real grade replaces the saved one.
            Move-Item -Force $tmp $out
            Write-Host ("      " + $hit.Matches[0].Groups[1].Value)
            continue
        }
        $failed = Join-Path $grades "$c.by-$Grader.error.txt"
        Move-Item -Force $tmp $failed
        if (Select-String -Path $failed -Pattern "RESOURCE_EXHAUSTED|quota|rate limit|usage limit" -Quiet) {
            Write-Host "      $Grader is out of quota. Stopping; earlier grades are unchanged. See $failed"
            break
        }
        Write-Host "      no verdict; earlier grade kept. See $failed"
    }
}
finally {
    Pop-Location
}

python (Join-Path $root "scripts\score.py") $Agent
