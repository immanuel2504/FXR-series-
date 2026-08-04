# Run the TCP client on a different PC

Use this when the reader is **not** reachable from the machine that holds this repo.

Main guide: [`SIMPLE_TCP_SETUP.md`](./SIMPLE_TCP_SETUP.md) — this page only replaces **step 4** (start the TCP client).

---

## Why this is needed

With `type: tcpip-server` the reader **waits** for a connection and never dials out.

So the client must run on a machine that can reach the reader over the network.

```text
REPO PC (no route to reader)        LAB PC (same LAN as reader)        READER
──────────────────────────          ───────────────────────────        ──────
holds tcp_client_test.py  ── copy → runs the client ── connect ──→  listens on 8081
                                    ←──── tag event JSON ─────────  type: tcpip-server
```

If the lab PC cannot reach the reader either, no client will work. Fix the network first.

---

## 0) Collect these first

| Item | Your value | Example |
|---|---|---|
| Reader IP | _______________ | `192.168.1.40` |
| TCP port | _______________ | `8081` (from `tcpipport`) |
| Lab PC has Python 3? | yes / no | `py -3 --version` |
| Lab PC on same LAN as reader? | yes / no | yes |

Prerequisite: `PUT /cloud/cloudConfig` with [`config/01_data_tcpip_server.json`](./config/01_data_tcpip_server.json) already returned OK.

---

## 1) Copy the client to the lab PC

Copy this one file:

```text
tcp_client_test.py
```

Prefer a browser view over a terminal? Copy [`tcp_dashboard.py`](./tcp_dashboard.py) instead — same single-file, no-install property. See [`TAG_DASHBOARD.md`](./TAG_DASHBOARD.md).

USB stick, network share, or email — anything works. Suggested destination: `C:\tcp_test\`.

**No pip install needed.** The client uses the Python standard library only (see [`requirements.txt`](./requirements.txt)).

`run_tcp_client.ps1` is optional. It only finds Python and forwards arguments.

---

## 2) Check Python on the lab PC

```powershell
py -3 --version
```

**Success:** a version number is printed (3.10+ recommended).

**If not found:** skip to [No Python on the lab PC](#no-python-on-the-lab-pc).

Note: bare `python` may open the Microsoft Store instead. Prefer `py -3`.

---

## 3) Confirm the lab PC can reach the reader

Do this **before** running the client. It separates two very different problems.

```powershell
Test-NetConnection <READER_IP> -Port 8081
```

| Result | Meaning | Next |
|---|---|---|
| `TcpTestSucceeded : True` | Reader is listening, network path is clear | Go to step 4 |
| `TcpTestSucceeded : False` | Port not open, or reader not reachable | Fix before continuing |

**If False, check:**

1. `PUT /cloud/cloudConfig` actually returned OK.
2. Port matches `tcpipport` in the config JSON.
3. Lab PC and reader are on the same LAN.
4. Firewall on lab PC / reader allows that port.

`Test-NetConnection` disconnects immediately, so it will never show tag data. It is a port check only.

---

## 4) Run the client

```powershell
cd C:\tcp_test
py -3 tcp_client_test.py --host <READER_IP> --port 8081
```

**What you should see**

```text
Connecting to <READER_IP>:8081 ...
Connected. Waiting for tag events... (Ctrl+C to stop)
```

Leave this window open. Silence here is normal — it is waiting for events.

**Keep retrying if the connection drops or you start out of order:**

```powershell
py -3 tcp_client_test.py --host <READER_IP> --port 8081 --reconnect
```

---

## 5) Start reading and present a tag

From wherever you drive the reader (Postman, curl, Web UI):

```text
PUT https://<READER_IP>/cloud/start
```

Then present an RFID tag to the antenna.

**Done when:** tag event JSON lines appear in the client window on the lab PC.

---

## Error meanings

| Client output | Meaning | Check |
|---|---|---|
| `Connection refused` | Reached the reader, nothing listening on that port | cloudConfig applied? correct port? |
| `Timed out` | Never reached the reader at all | reader IP, same LAN, firewall dropping |
| `Connection closed by reader` | Reader hung up cleanly | usually a reconfigure — use `--reconnect` |
| Connected, no events | Connection fine, reader not producing | `PUT /cloud/start`, antenna/power config |

---

## No Python on the lab PC

Nothing to copy or install — this is built into Windows:

```powershell
$client = New-Object System.Net.Sockets.TcpClient('<READER_IP>', 8081)
$reader = New-Object System.IO.StreamReader($client.GetStream())
while ($true) { $line = $reader.ReadLine(); if ($null -eq $line) { break }; Write-Host $line }
```

Ctrl+C to stop. `ReadLine()` handles the newline framing, same as the Python client.

Alternative: **PuTTY** with connection type **Raw**, host `<READER_IP>`, port `8081`.

---

## If you copied run_tcp_client.ps1

PowerShell blocks scripts copied from another machine. If it refuses to run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
```

Or just call the Python file directly (step 4) and ignore the wrapper.

---

## End-to-end order (quick)

```text
1. PUT /cloud/cloudConfig            (from any PC that can reach the reader)
2. Copy tcp_client_test.py           to the lab PC
3. Test-NetConnection <IP> -Port 8081  on the lab PC
4. py -3 tcp_client_test.py --host <IP> --port 8081
5. PUT /cloud/start
6. Present tag  ->  JSON in the lab PC window
```

---

## Worksheet

```text
Reader IP: ____________________
tcpipport: ____________________ (default 8081)
Step 1 file copied to lab PC: yes / no
Step 2 Python found: yes / no  (else PowerShell fallback)
Step 3 Test-NetConnection True: yes / no
Step 4 client connected: yes / no
Step 5 PUT /cloud/start OK: yes / no
Step 6 tag events received: yes / no
```

---

## Related

| Resource | Path |
|---|---|
| Main setup guide | [`SIMPLE_TCP_SETUP.md`](./SIMPLE_TCP_SETUP.md) |
| Client source | [`tcp_client_test.py`](./tcp_client_test.py) |
| Nonsecure config | [`config/01_data_tcpip_server.json`](./config/01_data_tcpip_server.json) |
| Secure TCP guide | [`SIMPLE_TCP_SECURE_SETUP.md`](./SIMPLE_TCP_SECURE_SETUP.md) |
