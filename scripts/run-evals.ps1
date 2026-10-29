# Runs the eval cases in Claude Code or Codex CLI, one fresh session per case.
#
# Run from the repo root:
#   .\scripts\run-evals.ps1                     # every case
#   .\scripts\run-evals.ps1 -Cases "trustly-*"  # cases matching a pattern
#   .\scripts\run-evals.ps1 -Agent codex        # Codex CLI instead of Claude Code
#
# For each case, it deletes any earlier changelog, starts a new non-interactive
# agent session, and saves the session's output to
# evals\results\<Agent>\<case>.log. Then it runs the scorer.
#
# Antigravity CLI isn't supported here; see evals\README.md.

param(
    [ValidateSet("claude", "codex")][string]$Agent = "claude",
    [string]$Cases = "*"
)

$ErrorActionPreference = "Stop"
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)  # send prompts to stdin as UTF-8
$root = Split-Path -Parent $PSScriptRoot
$work = Join-Path $root "evals\work"
$results = Join-Path $root "evals\results\$Agent"

# Make oasdiff available to the agent, even in a terminal opened before setup.
$tools = Join-Path $root "tools"
if (($env:Path -split ";") -notcontains $tools) { $env:Path = "$env:Path;$tools" }
if (-not (Get-Command oasdiff -ErrorAction SilentlyContinue)) {
    throw "oasdiff not found. Run .\scripts\setup.ps1 first."
}

New-Item -ItemType Directory -Force $results | Out-Null
$folders = Get-ChildItem -Directory -Path $work -Filter $Cases | Where-Object { $_.Name -notlike ".*" }
if (-not $folders) { throw "No case folders match '$Cases' in $work." }

Push-Location $work
try {
    foreach ($folder in $folders) {
        $c = $folder.Name
        $out = Join-Path $c "changelog-$Agent.md"
        $log = Join-Path $results "$c.log"
        Write-Host "=== $c"
        Remove-Item -ErrorAction SilentlyContinue $out
        $prompt = "Use the api-changelog skill. Write a changelog comparing $c/before.yaml (base) to $c/after.yaml (revision). Save it as $c/changelog-$Agent.md. Work only from the files in that folder."
        $ErrorActionPreference = "Continue"
        if ($Agent -eq "claude") {
            claude -p $prompt --allowedTools "Bash(oasdiff *)" "Read" "Grep" "Glob" "Write" 2>&1 | Out-File -Encoding utf8 $log
        } else {
            # workspace-write sandbox: it can run oasdiff and write in evals\work, nothing else.
            $prompt | codex exec --skip-git-repo-check --sandbox workspace-write - 2>&1 | Out-File -Encoding utf8 $log
        }
        $ErrorActionPreference = "Stop"
        if (Test-Path $out) { Write-Host "    written"; continue }
        Write-Host "    NO FILE WRITTEN. See $log"
        if (Select-String -Path $log -Pattern "usage limit|rate limit|quota|RESOURCE_EXHAUSTED" -Quiet) {
            Write-Host "    $Agent is out of quota. Stopping."
            break
        }
    }
}
finally {
    Pop-Location
}

python (Join-Path $root "scripts\score.py") $Agent
