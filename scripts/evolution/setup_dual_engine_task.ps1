# stigmergy-eb-edu 双引擎进化计划任务配置脚本
# 需要以管理员权限运行此脚本
# 功能: 同时运行原有进化引擎 + OpenCLAW风格引擎

$TaskName = "stigmergy-eb-edu-dual-evolution"
$TaskDescription = "电商实训平台双引擎进化 - 每30分钟执行(原有引擎+OpenCLAW风格)"
$ScriptPath = "F:\aa\stigmergy-eb-edu\scripts\evolution\dual_engine_evolution.bat"

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  stigmergy-eb-edu 双引擎进化计划任务" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# 检查管理员权限
$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "需要管理员权限!" -ForegroundColor Red
    Write-Host ""
    Write-Host "请右键点击此脚本，选择'以管理员身份运行'"
    Write-Host ""
    Write-Host "或者在管理员PowerShell中执行:" -ForegroundColor Yellow
    Write-Host "  powershell -ExecutionPolicy Bypass -File '$PSCommandPath'"
    Write-Host ""
    
    # 尝试自动提升权限
    Start-Process powershell -Verb RunAs -ArgumentList "-ExecutionPolicy Bypass -File `"$PSCommandPath`""
    exit
}

# 检查任务是否已存在
$existingTask = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue

if ($existingTask) {
    Write-Host "任务已存在，正在更新..." -ForegroundColor Yellow
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}

# 使用schtasks创建任务
$TaskCmd = "cmd /c `"$ScriptPath`""
schtasks /create /tn $TaskName /tr $TaskCmd /sc minute /mo 30 /rl HIGHEST /f

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "============================================" -ForegroundColor Green
    Write-Host " 双引擎定时任务创建成功!" -ForegroundColor Green
    Write-Host "============================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "任务名称: $TaskName" -ForegroundColor White
    Write-Host "执行频率: 每30分钟" -ForegroundColor White
    Write-Host "执行脚本: $ScriptPath" -ForegroundColor White
    Write-Host ""
    Write-Host "引擎1: 原有进化引擎 (evolution_auto.py)" -ForegroundColor Cyan
    Write-Host "引擎2: OpenCLAW风格引擎 (openclaw_evolution.py)" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "日志位置: " -ForegroundColor White
    Write-Host "  - 双引擎日志: reports\dual_engine_log.txt" -ForegroundColor Gray
    Write-Host "  - 引擎1输出: reports\engine1_output.txt" -ForegroundColor Gray
    Write-Host "  - 引擎2输出: reports\engine2_output.txt" -ForegroundColor Gray
    Write-Host ""
    Write-Host "管理命令:" -ForegroundColor Yellow
    Write-Host "  查看任务: schtasks /query /tn '$TaskName'" -ForegroundColor White
    Write-Host "  手动运行: schtasks /run /tn '$TaskName'" -ForegroundColor White
    Write-Host "  禁用任务: schtasks /change /tn '$TaskName' /disable" -ForegroundColor White
    Write-Host "  删除任务: schtasks /delete /tn '$TaskName' /f" -ForegroundColor White
    Write-Host ""
} else {
    Write-Host "任务创建失败，请检查权限" -ForegroundColor Red
    exit 1
}
