# AXIOM-01 local Blender runner (pure ASCII on purpose: Windows PowerShell 5.1 safe).
# Runs one headless Blender job, records ONLY its own PID, never stops other processes.
# Usage:
#   run_blender.ps1 -Script <file.py> [-ScriptArgs "--out X --label local"] [-Blend <file.blend>] [-TimeoutSec 1800] [-Log <file>]
#                   [-Cores 4] [-LowPriority] [-LockWaitSec 3600] [-NoLock]
# Eco mode (use it while the user runs VRChat or other heavy apps): -Cores N limits this Blender to N logical
# cores (Blender --threads N plus a CPU affinity mask), -LowPriority runs it at BelowNormal priority.
# Setting the environment variable AXIOM_ECO=1 turns both on (4 cores) without changing the call.
# Eco mode also turns itself on when VRChat.exe is running (the process list is only read, nothing is stopped).
# One Blender at a time: every call takes the lock file %TEMP%\cl_axiom\blender.lock first and waits its turn
# (up to -LockWaitSec), so several agents can share this runner without running Blender in parallel.
param(
    [Parameter(Mandatory = $true)][string]$Script,
    [string]$ScriptArgs = "",
    [string]$Blend = "",
    [int]$TimeoutSec = 1800,
    [string]$Log = "",
    [int]$Cores = 0,
    [switch]$LowPriority,
    [int]$LockWaitSec = 3600,
    [switch]$NoLock
)
$ErrorActionPreference = "Stop"

function Find-Blender {
    if ($env:AXIOM_BLENDER -and (Test-Path $env:AXIOM_BLENDER)) { return $env:AXIOM_BLENDER }
    $steam = "C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe"
    if (Test-Path $steam) { return $steam }
    $bf = Get-ChildItem "C:\Program Files\Blender Foundation\*\blender.exe" -ErrorAction SilentlyContinue | Sort-Object FullName -Descending
    if ($bf) { return $bf[0].FullName }
    $cmd = Get-Command blender -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    throw "Blender not found. Set AXIOM_BLENDER to blender.exe."
}

$blender = Find-Blender
$work = Join-Path $env:TEMP "cl_axiom"
New-Item -ItemType Directory -Force $work | Out-Null
if (-not $Log) { $Log = Join-Path $work ("blender_" + (Get-Date -Format "yyyyMMdd_HHmmss_fff") + ".log") }

$vrchat = Get-Process -Name VRChat -ErrorAction SilentlyContinue
if ($env:AXIOM_ECO -eq "1" -or $vrchat) { if ($Cores -le 0) { $Cores = 4 }; $LowPriority = $true }
$maxCores = [Environment]::ProcessorCount
if ($Cores -gt $maxCores) { $Cores = $maxCores }

$argList = @("--background", "--factory-startup")
if ($Cores -gt 0) { $argList += @("--threads", "$Cores") }
if ($Blend) { $argList += "`"$Blend`"" }
$argList += @("--python", "`"$Script`"")
if ($ScriptArgs) { $argList += @("--", $ScriptArgs) }

# Take the one-Blender-at-a-time lock (released when this script ends, even if it is stopped).
$lockStream = $null
if (-not $NoLock) {
    $lockPath = Join-Path $work "blender.lock"
    $waited = 0
    while ($true) {
        try {
            $lockStream = [System.IO.File]::Open($lockPath, [System.IO.FileMode]::OpenOrCreate, [System.IO.FileAccess]::ReadWrite, [System.IO.FileShare]::None)
            break
        } catch {
            if ($waited -ge $LockWaitSec) { Write-Output "[run_blender] LOCK TIMEOUT (another Blender job is still running)"; exit 125 }
            Start-Sleep -Seconds 2
            $waited += 2
        }
    }
    if ($waited -gt 0) { Write-Output ("[run_blender] waited " + $waited + " s for the lock") }
}

$p = Start-Process -FilePath $blender -ArgumentList $argList -PassThru -NoNewWindow `
    -RedirectStandardOutput $Log -RedirectStandardError ($Log + ".err")
$null = $p.Handle   # keep the handle so ExitCode is readable after exit
# Eco settings touch only the process we just started.
try {
    if ($Cores -gt 0) { $p.ProcessorAffinity = [IntPtr]([long]([math]::Pow(2, $Cores)) - 1) }
    if ($LowPriority) { $p.PriorityClass = "BelowNormal" }
} catch { Write-Output ("[run_blender] eco settings not applied: " + $_.Exception.Message) }
Write-Output ("[run_blender] pid=" + $p.Id + " cores=" + $Cores + " low=" + [bool]$LowPriority + " log=" + $Log)
if (-not $p.WaitForExit($TimeoutSec * 1000)) {
    # Only our own PID, and only after checking it is still the blender we started.
    $still = Get-Process -Id $p.Id -ErrorAction SilentlyContinue
    if ($still -and $still.Path -eq $blender) { Stop-Process -Id $p.Id -Force }
    Write-Output "[run_blender] TIMEOUT"
    if ($lockStream) { $lockStream.Close() }
    exit 124
}
$p.WaitForExit()
if ($lockStream) { $lockStream.Close() }
$code = $p.ExitCode
if ($null -eq $code) { Write-Output "[run_blender] exit=unknown (judge by the JSON verdict)"; exit 0 }
Write-Output ("[run_blender] exit=" + $code)
exit $code
