# Create self-signed TLS cert for the lab HTTPS file server (no Docker).
# Usage:
#   .\generate_server_tls.ps1
#   .\generate_server_tls.ps1 -CommonName "192.168.1.50"

param(
    [string]$CommonName = ""
)

$ErrorActionPreference = "Stop"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$TlsDir = Join-Path $Here "tls"
New-Item -ItemType Directory -Force -Path $TlsDir | Out-Null

if ([string]::IsNullOrWhiteSpace($CommonName)) {
    . (Join-Path $Here "Get-LabLanIp.ps1")
    $ip = Get-LabLanIp
    if (-not $ip) { $ip = "localhost" }
    $CommonName = $ip
}

$OpenSsl = $null
foreach ($candidate in @(
    "openssl",
    "C:\Program Files\Git\usr\bin\openssl.exe",
    "C:\Program Files\OpenSSL-Win64\bin\openssl.exe"
)) {
    if ($candidate -eq "openssl") {
        $cmd = Get-Command openssl -ErrorAction SilentlyContinue
        if ($cmd) { $OpenSsl = $cmd.Source; break }
    } elseif (Test-Path $candidate) {
        $OpenSsl = $candidate
        break
    }
}
if (-not $OpenSsl) {
    throw "openssl not found. Install Git for Windows or OpenSSL."
}

$Key = Join-Path $TlsDir "server.key"
$Crt = Join-Path $TlsDir "server.crt"

& $OpenSsl req -x509 -newkey rsa:2048 -nodes `
    -keyout $Key `
    -out $Crt `
    -days 365 `
    -subj "/CN=$CommonName"

if ($LASTEXITCODE -ne 0) {
    throw "openssl failed with exit code $LASTEXITCODE"
}

Write-Host "Created:"
Write-Host "  $Key"
Write-Host "  $Crt"
Write-Host "CN: $CommonName"
Write-Host "Next: .\start_https.ps1"
