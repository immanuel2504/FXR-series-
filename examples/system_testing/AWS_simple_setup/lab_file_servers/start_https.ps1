# Start lab HTTPS file server (serves ../certs — no Docker).
# Prerequisites:
#   1. Make PFX:  ..\make_aws_pfx.ps1
#   2. TLS cert:  .\generate_server_tls.ps1
#   3. Run:       .\start_https.ps1

param(
    [int]$Port = 8443
)

$ErrorActionPreference = "Stop"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$Certs = Join-Path (Split-Path -Parent $Here) "certs"
$Pfx = Join-Path $Certs "aws-iot-device.pfx"
$TlsCrt = Join-Path $Here "tls\server.crt"
$TlsKey = Join-Path $Here "tls\server.key"
$PyScript = Join-Path $Here "serve_https.py"

if (-not (Test-Path $Pfx)) {
    throw "Missing $Pfx`nRun first: ..\make_aws_pfx.ps1"
}
if (-not (Test-Path $TlsCrt) -or -not (Test-Path $TlsKey)) {
    throw "Missing TLS files in tls\`nRun first: .\generate_server_tls.ps1"
}

$Py = $null
foreach ($candidate in @("py", "python")) {
    $cmd = Get-Command $candidate -ErrorAction SilentlyContinue
    if ($cmd) { $Py = $cmd.Source; break }
}
if (-not $Py) {
    throw "Python not found. Install Python 3, then retry (use 'py' launcher)."
}

. (Join-Path $Here "Get-LabLanIp.ps1")
$lanIp = Get-LabLanIp
if (-not $lanIp) { $lanIp = "<YOUR_PC_LAN_IP>" }

Write-Host ""
Write-Host "=== Lab HTTPS file server (no Docker) ==="
Write-Host "Serving: $Certs"
Write-Host "Reader URL: https://${lanIp}:${Port}/aws-iot-device.pfx"
Write-Host ""
Write-Host "Install JSON tip (self-signed lab):"
Write-Host ("  `"url`": `"https://{0}:{1}/aws-iot-device.pfx`"" -f $lanIp, $Port)
Write-Host '  "authenticationType": "NONE"'
Write-Host '  "verifyPeer": false'
Write-Host '  "verifyHost": false'
Write-Host ""
Write-Host "Allow Windows Firewall for TCP $Port if the reader cannot connect."
Write-Host "Ctrl+C to stop."
Write-Host ""

if ($Py -like "*py.exe" -or (Split-Path -Leaf $Py) -eq "py.exe") {
    & $Py -3 $PyScript --port $Port --dir $Certs --cert $TlsCrt --key $TlsKey
} else {
    & $Py $PyScript --port $Port --dir $Certs --cert $TlsCrt --key $TlsKey
}
