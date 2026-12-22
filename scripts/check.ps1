# Local quality gate, the only gate (docs/adr/0008). The pre-push hook runs it
# before every push. Keep .github/workflows/ci.yml in step with these steps.
$ErrorActionPreference = 'Stop'
$root = git rev-parse --show-toplevel
Push-Location $root
$failed = @()
function Invoke-Step($name, [scriptblock]$block) {
    Write-Host "== $name" -ForegroundColor Cyan
    & $block
    if ($LASTEXITCODE -ne 0) { $script:failed += $name; Write-Host "   FAILED: $name" -ForegroundColor Red }
}
function Invoke-WebTypecheck {
    # the web reader is optional: without `npm ci` in web/ the step is skipped, not failed
    if (Test-Path (Join-Path $root 'web/node_modules')) { npm --prefix web run --silent typecheck }
    else { Write-Host '   skipped: web/node_modules not installed'; $global:LASTEXITCODE = 0 }
}
try {
    Invoke-Step 'ruff lint'      { uv run --frozen ruff check engine tests }
    Invoke-Step 'ruff format'    { uv run --frozen ruff format --check engine tests }
    Invoke-Step 'mypy'           { uv run --frozen mypy }
    Invoke-Step 'pytest'         { uv run --frozen pytest }
    Invoke-Step 'privacy-scan'   { uv run --frozen python -I -m stacklab.privacy.scan --repo-root . }
    Invoke-Step 'registry'       { uv run --frozen stacklab registry check }
    Invoke-Step 'content'        { uv run --frozen stacklab content check }
    Invoke-Step 'review sheets'  { uv run --frozen stacklab review sheet --check }
    Invoke-Step 'no-stub'        { uv run --frozen stacklab no-stub }
    Invoke-Step 'web typecheck'  { Invoke-WebTypecheck }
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
