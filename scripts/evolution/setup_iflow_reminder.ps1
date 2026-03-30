# stigmergy-eb-edu iFlow进化定时任务安装脚本
# 需要以管理员权限运行

$TaskName = "stigmergy-eb-edu-evolution-iflow"
$TaskDescription = "电商实训平台进化 - 每30分钟提醒在iFlow中执行进化"

# 检查管理员权限
$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "需要管理员权限，正在提升..." -ForegroundColor Yellow
    Start-Process powershell -Verb RunAs -ArgumentList "-ExecutionPolicy Bypass -File `"$PSCommandPath`""
    exit
}

# 删除旧任务
schtasks /delete /tn $TaskName /f 2>$null

# 创建提醒任务（打开记事本显示提醒）
$ReminderScript = @'
@echo off
echo ============================================ > %TEMP%\evolution_reminder.txt
echo stigmergy-eb-edu 进化检查提醒 >> %TEMP%\evolution_reminder.txt
echo ============================================ >> %TEMP%\evolution_reminder.txt
echo. >> %TEMP%\evolution_reminder.txt
echo 距离上次进化已超过30分钟 >> %TEMP%\evolution_reminder.txt
echo. >> %TEMP%\evolution_reminder.txt
echo 请在iFlow CLI中执行: >> %TEMP%\evolution_reminder.txt
echo   /evolve >> %TEMP%\evolution_reminder.txt
echo 或 >> %TEMP%\evolution_reminder.txt
echo   执行进化检查 >> %TEMP%\evolution_reminder.txt
echo. >> %TEMP%\evolution_reminder.txt
echo 项目路径: F:\aa\stigmergy-eb-edu >> %TEMP%\evolution_reminder.txt
echo ============================================ >> %TEMP%\evolution_reminder.txt
notepad %TEMP%\evolution_reminder.txt
'@

$ReminderScript | Out-File -FilePath "F:\aa\stigmergy-eb-edu\scripts\evolution\evolution_reminder.bat" -Encoding ASCII

# 创建定时任务
schtasks /create /tn $TaskName /tr "F:\aa\stigmergy-eb-edu\scripts\evolution\evolution_reminder.bat" /sc minute /mo 30 /rl HIGHEST /f

Write-Host ""
Write-Host "============================================" -ForegroundColor Green
Write-Host " iFlow进化提醒任务创建成功!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""
Write-Host "每30分钟会弹出提醒，提示您在iFlow中执行进化"
Write-Host ""
Write-Host "执行方式:" -ForegroundColor Cyan
Write-Host "  1. 提醒弹出时，打开iFlow CLI"
Write-Host "  2. 在iFlow中输入: /evolve"
Write-Host "  3. 进化将在iFlow对话中执行"
Write-Host ""