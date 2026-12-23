# Local quality gate, the only gate (docs/adr/0008). The pre-push hook runs it
# before every push. Keep .github/workflows/ci.yml in step with these steps.
# The steps do not depend on each other, so they run side by side; the test
# files are divided into groups and each file runs in exactly one of them.
$ErrorActionPreference = 'Stop'
$root = git rev-parse --show-toplevel
$TestGroups = 4
$steps = [System.Collections.ArrayList]@()
function Invoke-Step($name, [scriptblock]$block, $arguments = @()) {
    # a job is a separate process: it gets the step as text and reports its exit code last
    $job = Start-Job -ArgumentList $root, $block.ToString(), $arguments -ScriptBlock {
        param($root, $text, $arguments)
        [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
        $env:PYTHONUTF8 = '1'
        $env:NO_COLOR = '1'
        Set-Location $root
        $global:LASTEXITCODE = 0
        & ([scriptblock]::Create($text)) @arguments 2>&1 | ForEach-Object { "$_" }
        "exit:$LASTEXITCODE"
    }
    [void]$steps.Add(@{ Name = $name; Job = $job })
}

uv sync --frozen --quiet
if ($LASTEXITCODE -ne 0) { Write-Host 'check: FAILED (uv sync)' -ForegroundColor Red; exit 1 }

Invoke-Step 'ruff lint'      { uv run --frozen ruff check engine tests }
Invoke-Step 'ruff format'    { uv run --frozen ruff format --check engine tests }
Invoke-Step 'mypy'           { uv run --frozen mypy }
$testFiles = @(Get-ChildItem (Join-Path $root 'tests') -Recurse -Filter 'test_*.py' | Sort-Object Length -Descending)
for ($g = 0; $g -lt $TestGroups; $g++) {
    # dealt out there and back, so that no group gets the largest file of every row
    $group = @(for ($i = 0; $i -lt $testFiles.Count; $i++) { if (($i % (2 * $TestGroups)) -in $g, (2 * $TestGroups - 1 - $g)) { $testFiles[$i].FullName } })
    Invoke-Step "pytest $($g + 1)/$TestGroups" { uv run --frozen pytest -p no:cacheprovider @args } $group
}
Invoke-Step 'privacy-scan'   { uv run --frozen python -I -m stacklab.privacy.scan --repo-root . }
Invoke-Step 'registry'       { uv run --frozen stacklab registry check }
Invoke-Step 'content'        { uv run --frozen stacklab content check }
Invoke-Step 'situations'     { uv run --frozen stacklab situations check --seeds 8 }
Invoke-Step 'review sheets'  { uv run --frozen stacklab review sheet --check }
Invoke-Step 'no-stub'        { uv run --frozen stacklab no-stub }
# the web reader is optional: without `npm ci` in web/ its steps are skipped, not failed
foreach ($task in 'typecheck', 'lint', 'test') {
    Invoke-Step "web $task" {
        # npm.cmd, because npm.ps1 reads the command as text and loses @args: it then lists the scripts and succeeds
        if (Test-Path 'web/node_modules') { npm.cmd --prefix web run --silent @args }
        else { '   skipped: web/node_modules not installed'; $global:LASTEXITCODE = 0 }
    } @($task)
}

$failed = @()
$passed = 0
$web = 0
foreach ($step in $steps) {
    $output = @(Receive-Job $step.Job -Wait -AutoRemoveJob -ErrorAction Continue)
    # a step that died before reporting has no exit line and counts as failed
    $ok = $output.Count -gt 0 -and $output[-1] -eq 'exit:0'
    $lines = @($output | Where-Object { $_ -notmatch '^exit:-?\d+$' })
    Write-Host "== $($step.Name)" -ForegroundColor Cyan
    if ($ok) { $lines | Where-Object { $_.Trim() } | Select-Object -Last 1 | Write-Host } else { $lines | Write-Host }
    foreach ($line in $lines) {
        if ($step.Name -like 'pytest*' -and $line -match '(\d+) passed') { $passed += [int]$Matches[1] }
        if ($step.Name -eq 'web test' -and $line -match 'Tests\D+(\d+) passed') { $web = [int]$Matches[1] }
    }
    if (-not $ok) { $failed += $step.Name; Write-Host "   FAILED: $($step.Name)" -ForegroundColor Red }
}
Write-Host "tests: $passed passed, from $($testFiles.Count) files; web tests: $web passed"
if ($web -eq 0 -and (Test-Path 'web/node_modules')) { $failed += 'web tests: none ran' }
if ($failed.Count -gt 0) {
    Write-Host "check: FAILED ($($failed -join ', '))" -ForegroundColor Red
    exit 1
}
Write-Host "check: all steps passed" -ForegroundColor Green
exit 0
