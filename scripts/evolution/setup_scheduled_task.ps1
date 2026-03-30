# stigmergy-eb-edu Windows任务计划配置脚本
# 需要以管理员权限运行此脚本

$TaskName = "stigmergy-eb-edu-evolution"
$TaskDescription = "电商实训平台自动化进化检查 - 每30分钟执行"
$ScriptPath = "F:\aa\stigmergy-eb-edu\scripts\evolution\scheduled_evolution.bat"

# 检查管理员权限
$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host ""
    Write-Host "============================================" -ForegroundColor Red
    Write-Host " 需要管理员权限!" -ForegroundColor Red
    Write-Host "============================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "请右键点击此脚本，选择'以管理员身份运行'"
    Write-Host ""
    Write-Host "或者在管理员PowerShell中执行:" -ForegroundColor Cyan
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

# 使用schtasks创建任务 (兼容性更好)
$TaskCmd = "cmd /c `"$ScriptPath`""
schtasks /create /tn $TaskName /tr $TaskCmd /sc minute /mo 30 /rl HIGHEST /f

Write-Host ""
Write-Host "============================================" -ForegroundColor Green
Write-Host " 定时任务创建成功!" -ForegroundColor Green  
Write-Host "============================================" -ForegroundColor Green
Write-Host ""
Write-Host "任务名称: $TaskName"
Write-Host "执行频率: 每30分钟"
Write-Host "执行脚本: $ScriptPath"
Write-Host "日志位置: F:\aa\stigmergy-eb-edu\evolution.log"
Write-Host ""
Write-Host "管理命令:" -ForegroundColor Cyan
Write-Host "  查看任务: schtasks /query /tn '$TaskName'"
Write-Host "  手动运行: schtasks /run /tn '$TaskName'"
Write-Host "  禁用任务: schtasks /change /tn '$TaskName' /disable"
Write-Host "  删除任务: schtasks /delete /tn '$TaskName' /f"
Write-Host ""
