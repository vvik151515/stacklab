# Local quality gate: the same checks as CI. The pre-push hook runs it, so it
# gates every push even when GitHub Actions is unavailable (docs/adr/0005).
$ErrorActionPreference = 'Stop'
$root = git rev-parse --show-toplevel
Push-Location $root
$failed = @()
function Invoke-Step($name, [scriptblock]$block) {
    Write-Host "== $name" -ForegroundColor Cyan
    & $block
    if ($LASTEXITCODE -ne 0) { $script:failed += $name; Write-Host "   FAILED: $name" -ForegroundColor Red }
}
try {
    Invoke-Step 'ruff lint'      { uv run --frozen ruff check engine tests }
    Invoke-Step 'ruff format'    { uv run --frozen ruff format --check engine tests }
    Invoke-Step 'mypy'           { uv run --frozen mypy }
    Invoke-Step 'pytest'         { uv run --frozen pytest }
    Invoke-Step 'privacy-scan'   { uv run --frozen python -I -m tanoda.privacy.scan --repo-root . }
    Invoke-Step 'registry'       { uv run --frozen tanoda registry check }
    Invoke-Step 'content'        { uv run --frozen tanoda content check }
    Invoke-Step 'no-stub'        { uv run --frozen tanoda no-stub }
}
finally {
    Pop-Location
}
if ($failed.Count -gt 0) {
    Write-Host "check: FAILED ($($failed -join ', '))" -ForegroundColor Red
    exit 1
}
Write-Host "check: all steps passed" -ForegroundColor Green
exit 0
