# Setup Windows scheduled task for ever-running evolution
$TaskName = "stigmergy-eb-edu-ever-running"
$TaskDescription = "E-commerce training platform - continuous evolution"
$ScriptPath = "F:\aa\stigmergy-eb-edu\scripts\evolution\ever_running_evolution.bat"

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host " Setup Ever-Running Evolution Task" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Check admin rights
$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "Admin rights required!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please right-click and select 'Run as administrator'" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Or run in admin PowerShell:" -ForegroundColor Yellow
    Write-Host "  powershell -ExecutionPolicy Bypass -File '$PSCommandPath'" -ForegroundColor White
    Write-Host ""
    Start-Process powershell -Verb RunAs -ArgumentList "-ExecutionPolicy Bypass -File `"$PSCommandPath`""
    exit
}

# Check if task exists
$existingTask = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue

if ($existingTask) {
    Write-Host "Task exists, updating..." -ForegroundColor Yellow
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}

# Create task - run every hour
$TaskCmd = "cmd /c `"$ScriptPath`""
schtasks /create /tn $TaskName /tr $TaskCmd /sc HOURLY /rl HIGHEST /f

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "============================================" -ForegroundColor Green
    Write-Host " Task created successfully!" -ForegroundColor Green
    Write-Host "============================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Task Name: $TaskName" -ForegroundColor White
    Write-Host "Frequency: Every hour" -ForegroundColor White
    Write-Host "Duration: 30 min or 500 iterations per run" -ForegroundColor White
    Write-Host ""
    Write-Host "Functions:" -ForegroundColor Cyan
    Write-Host "  - Auto scan project for issues" -ForegroundColor White
    Write-Host "  - Auto execute tasks" -ForegroundColor White
    Write-Host "  - Reflection and learning" -ForegroundColor White
    Write-Host "  - Breakthrough and innovation" -ForegroundColor White
    Write-Host "  - Continuous iteration" -ForegroundColor White
    Write-Host ""
    Write-Host "Manage:" -ForegroundColor Yellow
    Write-Host "  Query: schtasks /query /tn '$TaskName'" -ForegroundColor White
    Write-Host "  Run:   schtasks /run /tn '$TaskName'" -ForegroundColor White
    Write-Host "  Stop:  schtasks /end /tn '$TaskName'" -ForegroundColor White
    Write-Host "  Delete: schtasks /delete /tn '$TaskName' /f" -ForegroundColor White
    Write-Host ""
} else {
    Write-Host "Task creation failed" -ForegroundColor Red
    exit 1
}