# Sets up the eval workspace on Windows.
#
# Run from the repo root in PowerShell:
#   .\scripts\setup.ps1
#
# It downloads oasdiff and the public specs, builds the eval cases, and copies
# the skill to where Claude Code and Antigravity CLI look for project skills.
# The specs are downloaded fresh each time and never committed: neither
# publisher states a license for redistributing them.

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

# 1. oasdiff
# A pinned release, checked against the checksums published with it.
$oasdiffVersion = "1.35.0"
$oasdiffSha256 = @{
    "amd64" = "5cdea2b64bd083d16dff19dba3aae011a0b7388ab33df81051cfc76800bf73e0"
    "arm64" = "da981a1d29092d43e692e65f90c5ce90232849e2aa9a7c1e417bd85108e58d98"
}
$tools = Join-Path $root "tools"
$oasdiff = Join-Path $tools "oasdiff.exe"
if ((Test-Path $oasdiff) -and -not ((& $oasdiff --version) -match [regex]::Escape($oasdiffVersion))) {
    Write-Host "Replacing $oasdiff with version $oasdiffVersion."
    Remove-Item $oasdiff
}
if (-not (Test-Path $oasdiff)) {
    New-Item -ItemType Directory -Force $tools | Out-Null
    $arch = if ($env:PROCESSOR_ARCHITECTURE -eq "ARM64") { "arm64" } else { "amd64" }
    $url = "https://github.com/oasdiff/oasdiff/releases/download/v$oasdiffVersion/oasdiff_${oasdiffVersion}_windows_$arch.tar.gz"
    $archive = Join-Path $tools "oasdiff.tar.gz"
    Write-Host "Downloading oasdiff $oasdiffVersion..."
    Invoke-WebRequest $url -OutFile $archive
    $hash = (Get-FileHash $archive -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($hash -ne $oasdiffSha256[$arch]) {
        Remove-Item $archive
        throw "The oasdiff download doesn't match its published checksum. Not installed."
    }
    tar -xzf $archive -C $tools
    Remove-Item $archive
}
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if (($userPath -split ";") -notcontains $tools) {
    [Environment]::SetEnvironmentVariable("Path", "$userPath;$tools", "User")
    Write-Host "Added $tools to your user PATH. Open a new terminal before starting an agent."
}
$env:Path = "$env:Path;$tools"
& $oasdiff --version

# 2. Public specs
$specs = Join-Path $root "specs"
New-Item -ItemType Directory -Force $specs | Out-Null
$sources = @{
    "trustly" = "https://amer.developers.trustly.com/openapi.yaml"
    "payabli" = "https://docs.payabli.com/openapi/api-reference.yaml"
}
foreach ($name in $sources.Keys) {
    Write-Host "Downloading the $name spec..."
    Invoke-WebRequest $sources[$name] -OutFile (Join-Path $specs "$name.yaml")
}

# 3. Eval cases
python -c "import yaml" 2>$null
if ($LASTEXITCODE -ne 0) { python -m pip install pyyaml }
python scripts/make_cases.py
if ($LASTEXITCODE -ne 0) { throw "make_cases.py failed" }

# 4. Install the skill where each agent looks for project skills
$work = Join-Path $root "evals\work"
foreach ($dir in @(".claude\skills", ".agents\skills")) {
    $dest = Join-Path $work "$dir\api-changelog"
    New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
    # Remove the old copy first. If $dest exists, Copy-Item -Recurse copies the
    # skill into a nested folder inside it, and the agents keep the old version.
    if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
    Copy-Item -Recurse -Force (Join-Path $root "skills\api-changelog") $dest
}
Write-Host "`nReady. Start an agent from evals\work. See evals\README.md."
