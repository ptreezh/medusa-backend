# OpenCLAW风格进化引擎 - PowerShell版本
# 位置: scripts/evolution/run_openclaw.ps1

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " 电商AI实训平台 - OpenCLAW风格进化引擎" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "[模式] 不眠不休持续进化" -ForegroundColor Yellow
Write-Host "[风格] OpenCLAW记忆机制" -ForegroundColor Yellow
Write-Host "[间隔] 每5分钟进化周期" -ForegroundColor Yellow
Write-Host ""
Write-Host "按 Ctrl+C 停止" -ForegroundColor Red
Write-Host ""

$ScriptDir = "F:\aa\stigmergy-eb-edu\scripts\evolution"
$Python = "python"

# 检查Python
try {
    & $Python --version | Out-Null
} catch {
    Write-Host "[错误] 未找到Python，请先安装Python 3.8+" -ForegroundColor Red
    Read-Host "按回车退出"
    exit 1
}

# 创建必要的目录
$EvolutionDir = "F:\aa\stigmergy-eb-edu\.evolution"
if (-not (Test-Path $EvolutionDir)) {
    New-Item -ItemType Directory -Path $EvolutionDir -Force | Out-Null
}

Write-Host "[启动] 进化引擎已启动" -ForegroundColor Green
Write-Host "[时间] $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
Write-Host ""

# 持续运行进化周期
$cycleCount = 0

try {
    while ($true) {
        $cycleCount++
        Write-Host "[$(Get-Date -Format 'HH:mm:ss')] 进化周期 #$cycleCount" -ForegroundColor Cyan
        
        & $Python "$ScriptDir\openclaw_evolution.py" --once
        
        Write-Host ""
        Write-Host "[$(Get-Date -Format 'HH:mm:ss')] 等待5分钟..." -ForegroundColor Gray
        
        Start-Sleep -Seconds 300
        
        Write-Host ""
    }
} catch [System.Management.Automation.InputObjectIsException] {
    Write-Host ""
    Write-Host "[停止] 进化引擎已手动停止" -ForegroundColor Yellow
} finally {
    Write-Host ""
    Write-Host "[结束] 运行了 $cycleCount 个进化周期" -ForegroundColor Green
}
