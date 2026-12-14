# Runs the whole eval in one command: rebuilds the cases, runs Claude Code and
# Codex CLI at the same time, scores both, and builds the review packets.
#
# Run from the repo root:
#   .\scripts\run-all.ps1            # a fresh run: rebuilds every case first
#   .\scripts\run-all.ps1 -Resume    # after a quota stop: runs only the cases
#                                    # that don't have a changelog yet
#
# Each agent's progress goes to evals\results\<agent>\run.txt. If an agent runs
# out of quota, it stops; run this script again later with -Resume.

param([switch]$Resume)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$tools = Join-Path $root "tools"
if (($env:Path -split ";") -notcontains $tools) { $env:Path = "$env:Path;$tools" }

if (-not $Resume) {
    Write-Host "Rebuilding the cases. This deletes evals\work, including earlier changelogs."
    python scripts\make_cases.py
    if ($LASTEXITCODE -ne 0) { throw "make_cases.py failed" }
    python scripts\check_cases.py
    if ($LASTEXITCODE -ne 0) { throw "check_cases.py failed: a case doesn't contain the change its answer key describes" }
}

$runEvals = Join-Path $PSScriptRoot "run-evals.ps1"
$jobs = foreach ($agent in "claude", "codex") {
    New-Item -ItemType Directory -Force "evals\results\$agent" | Out-Null
    $log = Join-Path $root "evals\results\$agent\run.txt"
    Write-Host "Starting $agent. Progress: $log"
    Start-Job -Name $agent -ArgumentList $runEvals, $agent, $log, $root, $env:Path -ScriptBlock {
        param($script, $agent, $log, $root, $path)
        Set-Location $root
        $env:Path = $path
        & $script -Agent $agent -OnlyMissing *>&1 | Out-File -Encoding utf8 $log
    }
}

Write-Host "Both agents are running. This can take an hour. You can leave it."
$jobs | Wait-Job | Out-Null
$jobs | Receive-Job -ErrorAction SilentlyContinue | Out-Null
$jobs | Remove-Job

foreach ($agent in "claude", "codex") {
    $log = Join-Path $root "evals\results\$agent\run.txt"
    $stopped = Select-String -Path $log -Pattern "out of quota" -Quiet
    $summary = Select-String -Path $log -Pattern "^Automatic checks passed|^Saved in the wrong folder" | ForEach-Object { $_.Line }
    Write-Host "`n$agent"
    $summary | ForEach-Object { Write-Host "  $_" }
    if ($stopped) { Write-Host "  Stopped: out of quota. Run .\scripts\run-all.ps1 -Resume after it resets." }
}

python scripts\review_packet.py | Out-Null
Write-Host "`nReview packets are in evals\review. Record your verdicts in evals\results\<agent>\scores.md, then run: python scripts\report.py"
