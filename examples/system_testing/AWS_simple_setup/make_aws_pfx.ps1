<#
.SYNOPSIS
  Build aws-iot-device.pfx from the files in certs/

.DESCRIPTION
  Steps (do in order):

  1. Create Thing in AWS IoT Core and download:
       - Device certificate  (...certificate.pem.crt)
       - Private key         (...private.pem.key)
       - Amazon Root CA 1

  2. Put renamed files in this folder's certs\ directory:
       certs\aws-pub.crt
       certs\aws-pvt.key
       certs\AmazonRootCA1.pem

  3. Run this script from AWS_simple_setup:
       cd examples\system_testing\AWS_simple_setup
       .\make_aws_pfx.ps1
       # or:
       .\make_aws_pfx.ps1 -PfxPassword "YourPassword"

  4. Script creates:
       certs\aws-iot-device.pfx

  5. Remember the PFX password — use it later as pfxPassword in:
       PUT_cloud_certificates\01_install\15_install_client_aws_iot_named.json

  6. Host aws-iot-device.pfx where the reader can download it (HTTPS/FTPS/SFTP),
     then PUT /cloud/certificates.

  Requires OpenSSL (Git for Windows includes it).

.EXAMPLE
  .\make_aws_pfx.ps1

.EXAMPLE
  .\make_aws_pfx.ps1 -PfxPassword "YourPassword"
#>

param(
    [string]$PfxPassword = ""
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Certs = Join-Path $Root "certs"
$OutPfx = Join-Path $Certs "aws-iot-device.pfx"

$Pub = Join-Path $Certs "aws-pub.crt"
$Key = Join-Path $Certs "aws-pvt.key"
$Ca  = Join-Path $Certs "AmazonRootCA1.pem"

Write-Host ""
Write-Host "=== Make AWS IoT PFX ==="
Write-Host "Step 1: AWS Thing certs already downloaded"
Write-Host "Step 2: Using renamed files in certs\"
Write-Host "         - aws-pub.crt"
Write-Host "         - aws-pvt.key"
Write-Host "         - AmazonRootCA1.pem"
Write-Host "Step 3: Building PFX with OpenSSL..."
Write-Host ""

foreach ($f in @($Pub, $Key, $Ca)) {
    if (-not (Test-Path $f)) {
        throw "Missing required file: $f`nPut the three renamed cert files in: $Certs"
    }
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
    throw "openssl not found. Install Git for Windows or OpenSSL, then retry."
}

if ([string]::IsNullOrWhiteSpace($PfxPassword)) {
    $secure = Read-Host "Enter PFX password" -AsSecureString
    $BSTR = [System.Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
    try {
        $PfxPassword = [System.Runtime.InteropServices.Marshal]::PtrToStringAuto($BSTR)
    } finally {
        [System.Runtime.InteropServices.Marshal]::ZeroFreeBSTR($BSTR)
    }
}

if ([string]::IsNullOrWhiteSpace($PfxPassword)) {
    throw "PFX password cannot be empty."
}

& $OpenSsl pkcs12 -export `
    -out $OutPfx `
    -inkey $Key `
    -in $Pub `
    -certfile $Ca `
    -passout "pass:$PfxPassword"

if ($LASTEXITCODE -ne 0) {
    throw "openssl failed with exit code $LASTEXITCODE"
}

Write-Host ""
Write-Host "Step 4: Created: $OutPfx"
Write-Host "Step 5: Save the PFX password for install JSON field: pfxPassword"
Write-Host "Step 6: Host this PFX for the reader, then PUT /cloud/certificates"
Write-Host "        Example body: ..\PUT_cloud_certificates\01_install\15_install_client_aws_iot_named.json"
Write-Host ""
