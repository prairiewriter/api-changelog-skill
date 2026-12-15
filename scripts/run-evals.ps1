# Runs the eval cases in Claude Code or Codex CLI, one fresh session per case.
#
# Run from the repo root:
#   .\scripts\run-evals.ps1                     # every case
#   .\scripts\run-evals.ps1 -Cases "trustly-*"  # cases matching a pattern
#   .\scripts\run-evals.ps1 -Agent codex        # Codex CLI instead of Claude Code
#   .\scripts\run-evals.ps1 -OnlyMissing        # skip cases that already have a changelog
#
# Each case runs in its own empty folder outside the repo. The folder holds
# only the case's two specs and a copy of the skill, so the agent can't see
# another agent's changelogs or the results of earlier runs. After the run,
# the changelog and review file are copied back to evals\work\<case>\, the
# session's output is saved to evals\results\<Agent>\<case>.log, and the
# scorer runs.
#
# Antigravity CLI isn't supported here; see evals\README.md.

param(
    [ValidateSet("claude", "codex")][string]$Agent = "claude",
    [string]$Cases = "*",
    [switch]$OnlyMissing
)

$ErrorActionPreference = "Stop"
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)  # send prompts to stdin as UTF-8
$root = Split-Path -Parent $PSScriptRoot
$work = Join-Path $root "evals\work"
$results = Join-Path $root "evals\results\$Agent"
$skill = Join-Path $root "skills\api-changelog"
$sandboxRoot = Join-Path ([System.IO.Path]::GetTempPath()) "api-changelog-evals"

# Make oasdiff available to the agent, even in a terminal opened before setup.
$tools = Join-Path $root "tools"
if (($env:Path -split ";") -notcontains $tools) { $env:Path = "$env:Path;$tools" }
if (-not (Get-Command oasdiff -ErrorAction SilentlyContinue)) {
    throw "oasdiff not found. Run .\scripts\setup.ps1 first."
}

New-Item -ItemType Directory -Force $results | Out-Null
$folders = Get-ChildItem -Directory -Path $work -Filter $Cases | Where-Object { $_.Name -notlike ".*" }
if (-not $folders) { throw "No case folders match '$Cases' in $work." }

foreach ($folder in $folders) {
    $c = $folder.Name
    $outName = "changelog-$Agent.md"
    $reviewName = "changelog-$Agent.review.md"
    $log = Join-Path $results "$c.log"
    if ($OnlyMissing -and (Test-Path (Join-Path $folder.FullName $outName))) {
        Write-Host "=== $c (already done, skipped)"
        continue
    }
    Write-Host "=== $c"

    # Remove this agent's earlier output for the case.
    Remove-Item -ErrorAction SilentlyContinue (Join-Path $folder.FullName $outName), (Join-Path $folder.FullName $reviewName)

    # Build the isolated folder: <sandbox>\<case>\before.yaml and after.yaml, plus the skill.
    $sandbox = Join-Path $sandboxRoot "$Agent-$c"
    if (Test-Path $sandbox) { Remove-Item -Recurse -Force $sandbox }
    $caseDir = Join-Path $sandbox $c
    New-Item -ItemType Directory -Force $caseDir | Out-Null
    Copy-Item (Join-Path $folder.FullName "before.yaml"), (Join-Path $folder.FullName "after.yaml") $caseDir
    foreach ($dir in @(".claude\skills", ".agents\skills")) {
        New-Item -ItemType Directory -Force (Join-Path $sandbox $dir) | Out-Null
        Copy-Item -Recurse $skill (Join-Path $sandbox "$dir\api-changelog")
    }

    $prompt = "Use the api-changelog skill. Write a changelog comparing $c/before.yaml (base) to $c/after.yaml (revision). Save it as $c/$outName. Work only from the files in that folder."
    Push-Location $sandbox
    $ErrorActionPreference = "Continue"
    try {
        if ($Agent -eq "claude") {
            # Python is allowed only for the skill's own script, by its exact
            # path: "Bash(python *)" would let the agent run any Python code.
            $tool = ".claude/skills/api-changelog/scripts/changelog_tool.py"
            # stream-json with --verbose records every step, including each
            # command and its output, so the log shows whether the agent ran
            # prepare and check, not just what it said at the end.
            claude -p $prompt --output-format stream-json --verbose --allowedTools "Bash(oasdiff *)" "Bash(python $tool *)" "Bash(python3 $tool *)" "Bash(py $tool *)" "Read" "Grep" "Glob" "Write" "Edit" 2>&1 | Out-File -Encoding utf8 $log
        } else {
            # workspace-write sandbox: it can run oasdiff and write in the isolated folder.
            $prompt | codex exec --skip-git-repo-check --sandbox workspace-write - 2>&1 | Out-File -Encoding utf8 $log
        }
    }
    finally {
        $ErrorActionPreference = "Stop"
        Pop-Location
    }

    # The prompt asks for <case>\<file>. If the agent saved somewhere else in
    # the isolated folder, recover the file and record that it was misplaced.
    $out = Join-Path $caseDir $outName
    $where = "written"
    if (-not (Test-Path $out)) {
        $found = Get-ChildItem -Recurse -File -Path $sandbox -Filter $outName |
            Where-Object { $_.FullName -notmatch '\\\.(claude|agents)\\' } | Select-Object -First 1
        if ($found) {
            $out = $found.FullName
            $where = "written, but saved in the wrong folder ($($found.DirectoryName)); recovered"
            Add-Content -Encoding utf8 $log "`n[run-evals] The agent saved $outName in $($found.DirectoryName), not in $caseDir. Recovered."
        }
    }
    if (Test-Path $out) {
        Copy-Item $out (Join-Path $folder.FullName $outName)
        $review = Join-Path (Split-Path $out) $reviewName
        if (Test-Path $review) { Copy-Item $review (Join-Path $folder.FullName $reviewName) } else { Write-Host "    no review file" }
        Remove-Item -Recurse -Force $sandbox
        Write-Host "    $where"
        continue
    }
    Write-Host "    NO FILE WRITTEN. See $log. The isolated folder is kept at $sandbox."
    if (Select-String -Path $log -Pattern "usage limit|rate limit|hit your .*limit|limit .* resets|quota|RESOURCE_EXHAUSTED" -Quiet) {
        Write-Host "    $Agent is out of quota. Stopping."
        break
    }
}

python (Join-Path $root "scripts\score.py") $Agent
