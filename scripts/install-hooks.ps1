# Point git at the versioned hooks in scripts/hooks (repository-local setting only).
$ErrorActionPreference = 'Stop'
$root = git rev-parse --show-toplevel
Push-Location $root
try {
    git config --local core.hooksPath scripts/hooks
    Write-Host "core.hooksPath = $(git config --local core.hooksPath)"
}
finally {
    Pop-Location
}
