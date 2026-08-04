# Lab file servers (no Docker)

Host `certs/aws-iot-device.pfx` so the reader can download it via `PUT /cloud/certificates`.

Supported schemes: **HTTPS**, **FTPS**, **SFTP**.

---

## Works on every Windows machine

Each PC has a **different LAN IP**. Do not hardcode `192.168.x.x` in docs or JSON.

### One-time tools on that PC

| Need | Why |
|---|---|
| Python 3 (`py` or `python`) | Runs the HTTPS server |
| OpenSSL (Git for Windows) | Builds PFX + self-signed TLS |
| Same LAN as the reader | Reader must reach this PC |

Python deps: see [`requirements.txt`](./requirements.txt) (stdlib only — nothing to `pip install`).

### Every machine — same steps

1. Copy/clone this repo (or at least `AWS_simple_setup/`).
2. Put these three files in `AWS_simple_setup/certs/` (or copy from another lab PC):
   - `aws-pub.crt`
   - `aws-pvt.key`
   - `AmazonRootCA1.pem`
3. Run **one command**:

```powershell
cd examples\system_testing\AWS_simple_setup\lab_file_servers
.\run_https_lab.ps1 -PfxPassword "labpass123"
```

That script, on **this** machine:

- checks Python + OpenSSL  
- builds `certs/aws-iot-device.pfx` if missing  
- detects **this PC’s** LAN IP (skips `127.*` and `169.254.*`)  
- generates TLS for that IP  
- writes `install_body.local.json` with the correct URL  
- tries to open firewall TCP 8443  
- starts the HTTPS server  

4. Use the URL printed for **this** PC, e.g.:

```text
https://<THIS_PC_IP>:8443/aws-iot-device.pfx
```

Or open `install_body.local.json` and `PUT` that body to the reader.

### Why it is not “one fixed URL for all machines”

| Machine | Example IP | Reader URL |
|---|---|---|
| Your laptop | `192.168.1.35` | `https://192.168.1.35:8443/...` |
| Lab desktop | `10.0.0.12` | `https://10.0.0.12:8443/...` |

The **scripts** are portable. The **URL** always uses the host PC’s current IP (`run_https_lab.ps1` fills that in).

---

## HTTPS — manual steps (same as the one-command script)

```powershell
cd examples\system_testing\AWS_simple_setup
.\make_aws_pfx.ps1 -PfxPassword "labpass123"

cd lab_file_servers
.\generate_server_tls.ps1          # uses this PC's LAN IP
.\start_https.ps1
```

Install body (self-signed lab) — replace IP with what the script prints:

```json
{
  "name": "AWS_IOT_CLIENT",
  "type": "client",
  "url": "https://<THIS_PC_LAN_IP>:8443/aws-iot-device.pfx",
  "authenticationType": "NONE",
  "pfxPassword": "labpass123",
  "verifyPeer": false,
  "verifyHost": false
}
```

`PUT https://<READER_IP>/cloud/certificates`

### Files

| File | Purpose |
|---|---|
| `run_https_lab.ps1` | **Use this** — portable one-command start |
| `Get-LabLanIp.ps1` | Picks a real LAN IPv4 |
| `generate_server_tls.ps1` | Self-signed `tls/server.crt` + `server.key` |
| `serve_https.py` | HTTPS static file server |
| `start_https.ps1` | Starts the server and prints the reader URL |
| `install_body.local.json` | Generated per machine (gitignored) |

---

## SFTP (optional — Windows OpenSSH, no Docker)

1. Install/enable **OpenSSH Server** (Windows Settings → Optional features, or):

```powershell
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
Start-Service sshd
Set-Service -Name sshd -StartupType Automatic
```

2. Put `aws-iot-device.pfx` in a folder the SSH user can read.

3. Reader URL (use **that** PC’s IP):

```text
sftp://<THIS_PC_LAN_IP>/path/to/aws-iot-device.pfx
```

---

## FTPS (optional — no script in this folder)

Use IIS FTP + SSL, FileZilla Server, etc. on that machine, then:

```text
ftps://<THIS_PC_LAN_IP>/aws-iot-device.pfx
```

---

## Simple path (no file server on any machine)

Skip this folder. Copy PEM/key files to the reader `/data/apps/` — see [`../SIMPLE_AWS_SETUP.md`](../SIMPLE_AWS_SETUP.md).
