# deploy-sci-review-skills.ps1
# 把 22 个 sci-review-* + paper-lookup skill 部署到 Codex 用户 skill 目录
# 用法: 在 Codex 桌面 app 完全关闭时,运行此脚本
# 然后重启 Codex app,所有 skill 会通过 $sci-review-expert 等调用

$ErrorActionPreference = "Stop"
$src = Join-Path $PSScriptRoot "skills"
$dst = "$env:USERPROFILE\.codex\skills"

if (-not (Test-Path $src)) {
    Write-Error "Source not found: $src"
    exit 1
}
if (-not (Test-Path $dst)) {
    Write-Error "Destination not found: $dst (is Codex installed?)"
    exit 1
}

$names = Get-ChildItem $src -Directory | Select-Object -ExpandProperty Name | Sort-Object
Write-Host "Found $($names.Count) skills to deploy:" -ForegroundColor Cyan
$names | ForEach-Object { Write-Host "  - $_" }
Write-Host ""

$ok = 0; $fail = 0
foreach ($n in $names) {
    $s = Join-Path $src $n
    $d = Join-Path $dst $n
    if (Test-Path $d) {
        try { Remove-Item -Path $d -Recurse -Force -ErrorAction Stop }
        catch {
            Write-Host "  SKIP  $n  (delete failed: $($_.Exception.Message))" -ForegroundColor Yellow
            $fail++; continue
        }
    }
    try {
        Copy-Item -Path $s -Destination $d -Recurse -Force -ErrorAction Stop
        $count = (Get-ChildItem $d -Recurse -File | Measure-Object).Count
        Write-Host "  OK    $n  ($count files)" -ForegroundColor Green
        $ok++
    } catch {
        Write-Host "  FAIL  $n  $($_.Exception.Message)" -ForegroundColor Red
        $fail++
    }
}

Write-Host ""
Write-Host "Summary: $ok ok, $fail fail" -ForegroundColor $(if($fail -eq 0){"Green"}else{"Yellow"})
Write-Host ""
Write-Host "Next: open Codex desktop app and try `$sci-review-expert" -ForegroundColor Cyan