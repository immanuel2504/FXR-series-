<#
.SYNOPSIS
  One-command lab HTTPS file server — works on any Windows PC with Python + OpenSSL.

.DESCRIPTION
  On each machine this script will:
    1. Check Python and OpenSSL
    2. Ensure certs\aws-iot-device.pfx exists (build it if the 3 PEM files are present)
    3. Generate self-signed TLS for THIS machine's LAN IP
    4. Write install_body.local.json with the correct URL for this PC
    5. Start HTTPS on port 8443 (serves ../certs)

  Per-machine you still need:
    - Python 3 (py or python on PATH)
    - OpenSSL (Git for Windows is enough)
    - Reader and this PC on the same LAN
    - Windows Firewall allow TCP 8443 (script can add a rule if run as Admin)

.EXAMPLE
  .\run_https_lab.ps1

.EXAMPLE
  .\run_https_lab.ps1 -PfxPassword "labpass123" -Port 8443
#>

param(
    [int]$Port = 8443,
    [string]$PfxPassword = "",
    [switch]$SkipFirewall
)

$ErrorActionPreference = "Stop"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
. (Join-Path $Here "Get-LabLanIp.ps1")

$Root = Split-Path -Parent $Here
$Certs = Join-Path $Root "certs"
$Pfx = Join-Path $Certs "aws-iot-device.pfx"
$MakePfx = Join-Path $Root "make_aws_pfx.ps1"
$GenTls = Join-Path $Here "generate_server_tls.ps1"
$StartHttps = Join-Path $Here "start_https.ps1"
$LocalJson = Join-Path $Here "install_body.local.json"

Write-Host ""
Write-Host "=== HTTPS lab server (any Windows machine) ==="
Write-Host ""

# --- 1) Prerequisites ---
$Py = $null
foreach ($candidate in @("py", "python")) {
    $cmd = Get-Command $candidate -ErrorAction SilentlyContinue
    if ($cmd) { $Py = $cmd.Source; break }
}
if (-not $Py) {
    throw @"
Python 3 not found on this machine.
Install from https://www.python.org/downloads/ (check 'Add python.exe to PATH'),
or install from Microsoft Store, then re-open PowerShell and retry.
"@
}

$OpenSslOk = $false
foreach ($candidate in @(
    "openssl",
    "C:\Program Files\Git\usr\bin\openssl.exe",
    "C:\Program Files\OpenSSL-Win64\bin\openssl.exe"
)) {
    if ($candidate -eq "openssl") {
        if (Get-Command openssl -ErrorAction SilentlyContinue) { $OpenSslOk = $true; break }
    } elseif (Test-Path $candidate) { $OpenSslOk = $true; break }
}
if (-not $OpenSslOk) {
    throw @"
OpenSSL not found on this machine.
Install Git for Windows (includes openssl), then retry:
https://git-scm.com/download/win
"@
}

Write-Host "[OK] Python: $Py"
Write-Host "[OK] OpenSSL found"

# --- 2) PFX ---
if (-not (Test-Path $Pfx)) {
    $needed = @(
        (Join-Path $Certs "aws-pub.crt"),
        (Join-Path $Certs "aws-pvt.key"),
        (Join-Path $Certs "AmazonRootCA1.pem")
    )
    $missing = $needed | Where-Object { -not (Test-Path $_) }
    if ($missing) {
        throw @"
Missing PFX and missing source certs on this machine.
Put these in: $Certs
  aws-pub.crt
  aws-pvt.key
  AmazonRootCA1.pem
Then run again (or run ..\make_aws_pfx.ps1 first).
Missing:
$($missing -join "`n")
"@
    }
    Write-Host "[..] Building PFX from certs\ ..."
    if ($PfxPassword) {
        & $MakePfx -PfxPassword $PfxPassword
    } else {
        & $MakePfx
    }
} else {
    Write-Host "[OK] PFX exists: $Pfx"
}

# --- 3) LAN IP + TLS for THIS machine ---
$lanIp = Get-LabLanIp
if (-not $lanIp) {
    throw "Could not detect a LAN IPv4 address. Connect Wi-Fi/Ethernet and retry."
}
Write-Host "[OK] This machine LAN IP: $lanIp"

Write-Host "[..] Generating TLS for CN=$lanIp ..."
& $GenTls -CommonName $lanIp

# --- 4) Local install body (machine-specific; not a template) ---
if (-not $PfxPassword) {
    $PfxPassword = "CHANGE_ME_PFX_PASSWORD"
}
$body = [ordered]@{
    name               = "AWS_IOT_CLIENT"
    type               = "client"
    url                = "https://${lanIp}:${Port}/aws-iot-device.pfx"
    authenticationType = "NONE"
    pfxPassword        = $PfxPassword
    verifyPeer         = $false
    verifyHost         = $false
}
$body | ConvertTo-Json | Set-Content -Path $LocalJson -Encoding UTF8
Write-Host "[OK] Wrote reader install body: $LocalJson"

# --- 5) Firewall (best-effort) ---
if (-not $SkipFirewall) {
    $ruleName = "FXR Lab HTTPS PFX $Port"
    $existing = Get-NetFirewallRule -DisplayName $ruleName -ErrorAction SilentlyContinue
    if (-not $existing) {
        try {
            New-NetFirewallRule -DisplayName $ruleName -Direction Inbound -Protocol TCP -LocalPort $Port -Action Allow -Profile Any -ErrorAction Stop | Out-Null
            Write-Host "[OK] Firewall rule added for TCP $Port"
        } catch {
            Write-Host "[!!] Could not add firewall rule (run PowerShell as Admin once if reader cannot connect)."
        }
    } else {
        Write-Host "[OK] Firewall rule already present"
    }
}

Write-Host ""
Write-Host "Reader URL:  https://${lanIp}:${Port}/aws-iot-device.pfx"
Write-Host "Install JSON: $LocalJson"
Write-Host "On another PC: clone/copy this repo folder, put certs in certs\, run this same script."
Write-Host ""

& $StartHttps -Port $Port
