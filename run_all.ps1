$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest
Push-Location $PSScriptRoot
try {
    python run_all.py @args
    if ($LASTEXITCODE -ne 0) {
        throw "Artifact verification failed with exit code $LASTEXITCODE"
    }
}
finally {
    Pop-Location
}
