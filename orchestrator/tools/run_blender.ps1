# AXIOM-01 local Blender runner (pure ASCII on purpose: Windows PowerShell 5.1 safe).
# Runs one headless Blender job, records ONLY its own PID, never stops other processes.
# Usage:
#   run_blender.ps1 -Script <file.py> [-ScriptArgs "--out X --label local"] [-Blend <file.blend>] [-TimeoutSec 1800] [-Log <file>]
param(
    [Parameter(Mandatory = $true)][string]$Script,
    [string]$ScriptArgs = "",
    [string]$Blend = "",
    [int]$TimeoutSec = 1800,
    [string]$Log = ""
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

$argList = @("--background", "--factory-startup")
if ($Blend) { $argList += "`"$Blend`"" }
$argList += @("--python", "`"$Script`"")
if ($ScriptArgs) { $argList += @("--", $ScriptArgs) }

$p = Start-Process -FilePath $blender -ArgumentList $argList -PassThru -NoNewWindow `
    -RedirectStandardOutput $Log -RedirectStandardError ($Log + ".err")
$null = $p.Handle   # keep the handle so ExitCode is readable after exit
Write-Output ("[run_blender] pid=" + $p.Id + " log=" + $Log)
if (-not $p.WaitForExit($TimeoutSec * 1000)) {
    # Only our own PID, and only after checking it is still the blender we started.
    $still = Get-Process -Id $p.Id -ErrorAction SilentlyContinue
    if ($still -and $still.Path -eq $blender) { Stop-Process -Id $p.Id -Force }
    Write-Output "[run_blender] TIMEOUT"
    exit 124
}
$p.WaitForExit()
$code = $p.ExitCode
if ($null -eq $code) { Write-Output "[run_blender] exit=unknown (judge by the JSON verdict)"; exit 0 }
Write-Output ("[run_blender] exit=" + $code)
exit $code
