# 电商AI实训平台 - 不眠不休进化系统安装脚本
# 使用Windows计划任务实现开机自启

param(
    [switch]$Uninstall,
    [switch]$Status
)

$TaskName = "StigmergyEBEduEvolution"
$ScriptPath = "F:\aa\stigmergy-eb-edu\scripts\evolution\run_ever_running.bat"
$Description = "电商AI实训平台 - 不眠不休持续进化引擎"

function Install-Service {
    Write-Host "正在安装进化系统服务..." -ForegroundColor Cyan
    
    # 检查脚本是否存在
    if (-not (Test-Path $ScriptPath)) {
        Write-Host "[错误] 脚本不存在: $ScriptPath" -ForegroundColor Red
        exit 1
    }
    
    # 删除已存在的任务（如果存在）
    $existingTask = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
    if ($existingTask) {
        Write-Host "已存在同名任务，正在删除..." -ForegroundColor Yellow
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    }
    
    # 创建触发器 - 计算机启动时
    $trigger = New-ScheduledTaskTrigger -AtStartup
    
    # 创建操作 - 运行批处理文件
    $action = New-ScheduledTaskAction -Execute "cmd.exe" -Argument "/c `"$ScriptPath`""
    
    # 创建任务设置
    $settings = New-ScheduledTaskSettingsSet `
        -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries `
        -StartWhenAvailable `
        -RunOnlyIfNetworkAvailable:$false `
        -DontStopOnIdleEnd `
        -ExecutionTimeLimit (New-TimeSpan -Hours 24)
    
    # 创建任务主体
    $principal = New-ScheduledTaskPrincipal `
        -UserId "SYSTEM" `
        -LogonType ServiceAccount `
        -RunLevel Highest
    
    # 注册任务
    Register-ScheduledTask `
        -TaskName $TaskName `
        -Trigger $trigger `
        -Action $action `
        -Settings $settings `
        -Principal $principal `
        -Description $Description `
        -Force
    
    Write-Host ""
    Write-Host "====================================" -ForegroundColor Green
    Write-Host "  进化系统服务安装成功！" -ForegroundColor Green
    Write-Host "====================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "任务名称: $TaskName" -ForegroundColor White
    Write-Host "启动方式: 计算机开机自动启动" -ForegroundColor White
    Write-Host "运行间隔: 每5分钟" -ForegroundColor White
    Write-Host ""
    Write-Host "查看状态: Get-ScheduledTask -TaskName $TaskName" -ForegroundColor Gray
    Write-Host "手动启动: Start-ScheduledTask -TaskName $TaskName" -ForegroundColor Gray
    Write-Host "停止任务: Stop-ScheduledTask -TaskName $TaskName" -ForegroundColor Gray
    Write-Host "卸载服务: .\install_evolution_service.ps1 -Uninstall" -ForegroundColor Gray
    Write-Host ""
}

function Uninstall-Service {
    Write-Host "正在卸载进化系统服务..." -ForegroundColor Cyan
    
    $existingTask = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
    if ($existingTask) {
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
        Write-Host "[OK] 任务已卸载" -ForegroundColor Green
    } else {
        Write-Host "[信息] 任务不存在，无需卸载" -ForegroundColor Yellow
    }
}

function Show-Status {
    Write-Host "====================================" -ForegroundColor Cyan
    Write-Host "  进化系统服务状态" -ForegroundColor Cyan
    Write-Host "====================================" -ForegroundColor Cyan
    Write-Host ""
    
    $task = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
    
    if ($task) {
        $info = Get-ScheduledTaskInfo -TaskName $TaskName
        
        Write-Host "任务名称: $TaskName" -ForegroundColor White
        Write-Host "状态: $($task.State)" -ForegroundColor $(if ($task.State -eq 'Ready') { 'Green' } else { 'Yellow' })
        Write-Host "上次运行: $($info.LastRunTime)" -ForegroundColor White
        Write-Host "下次运行: $($info.NextRunTime)" -ForegroundColor White
        Write-Host ""
        
        # 检查进程是否在运行
        $process = Get-Process -Name "python" -ErrorAction SilentlyContinue | Where-Object { $_.CommandLine -like "*hook_timer*" }
        if ($process) {
            Write-Host "进化引擎: 运行中 (PID: $($process.Id))" -ForegroundColor Green
        } else {
            Write-Host "进化引擎: 未运行" -ForegroundColor Yellow
        }
    } else {
        Write-Host "任务未安装" -ForegroundColor Yellow
        Write-Host "安装: .\install_evolution_service.ps1" -ForegroundColor Gray
    }
    
    Write-Host ""
    
    # 检查状态文件
    $stateFile = "F:\aa\stigmergy-eb-edu\.evolution\state.json"
    if (Test-Path $stateFile) {
        $state = Get-Content $stateFile -Raw | ConvertFrom-Json
        Write-Host "====================================" -ForegroundColor Cyan
        Write-Host "  进化状态" -ForegroundColor Cyan
        Write-Host "====================================" -ForegroundColor Cyan
        Write-Host "最后进化: $($state.last_evolution)" -ForegroundColor White
        Write-Host "连续成功: $($state.consecutive_success)" -ForegroundColor White
        Write-Host "连续失败: $($state.consecutive_fail)" -ForegroundColor White
    }
    
    # 检查队列
    $queueFile = "F:\aa\stigmergy-eb-edu\.evolution\queue.json"
    if (Test-Path $queueFile) {
        $queue = Get-Content $queueFile -Raw | ConvertFrom-Json
        Write-Host ""
        Write-Host "====================================" -ForegroundColor Cyan
        Write-Host "  任务队列" -ForegroundColor Cyan
        Write-Host "====================================" -ForegroundColor Cyan
        Write-Host "待处理: $($queue.pending.Count)" -ForegroundColor White
        Write-Host "进行中: $($queue.running.Count)" -ForegroundColor White
        Write-Host "已完成: $($queue.completed.Count)" -ForegroundColor White
        Write-Host "已失败: $($queue.failed.Count)" -ForegroundColor White
    }
    
    Write-Host ""
}

# 主逻辑
if ($Uninstall) {
    Uninstall-Service
} elseif ($Status) {
    Show-Status
} else {
    Install-Service
}