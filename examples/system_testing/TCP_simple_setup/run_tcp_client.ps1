<#
.SYNOPSIS
  Start the lab TCP client that receives tag events from the reader.

.DESCRIPTION
  Prerequisites:
    1. PUT config\01_data_tcpip_server.json to the reader (/cloud/cloudConfig)
    2. Run this script
    3. PUT /cloud/start on the reader
    4. Present a tag

.EXAMPLE
  .\run_tcp_client.ps1 -ReaderIp 192.168.1.40

.EXAMPLE
  .\run_tcp_client.ps1 -ReaderIp 192.168.1.40 -Port 8081 -Reconnect
#>

param(
    [Parameter(Mandatory = $true)]
    [string]$ReaderIp,

    [int]$Port = 8081,

    [switch]$Reconnect
)

$ErrorActionPreference = "Stop"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$PyScript = Join-Path $Here "tcp_client_test.py"

$Py = $null
foreach ($candidate in @("py", "python")) {
    $cmd = Get-Command $candidate -ErrorAction SilentlyContinue
    if ($cmd) { $Py = $cmd.Source; break }
}
if (-not $Py) {
    throw "Python 3 not found. Install Python, then retry."
}

Write-Host ""
Write-Host "=== TCP simple lab client ==="
Write-Host "Reader:  ${ReaderIp}:${Port}"
Write-Host "Config:  PUT config\01_data_tcpip_server.json -> /cloud/cloudConfig"
Write-Host "Then:    PUT /cloud/start  and present a tag"
Write-Host "Guide:   SIMPLE_TCP_SETUP.md"
Write-Host ""

$argsList = @("--host", $ReaderIp, "--port", "$Port")
if ($Reconnect) { $argsList += "--reconnect" }

if ((Split-Path -Leaf $Py) -eq "py.exe") {
    & $Py -3 $PyScript @argsList
} else {
    & $Py $PyScript @argsList
}
