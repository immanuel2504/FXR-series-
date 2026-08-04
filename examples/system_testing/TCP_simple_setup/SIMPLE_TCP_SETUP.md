# Simple TCP tag data setup (lab)

Beginner path: **no TLS**, **no certificates**, **no MQTT/AWS**.

Configure the reader as `tcpip-server` → connect a PC client → start inventory → receive tag events.

Official Zebra guide: [TCP/IP RM — nonsecure endpoint](https://zebradevs.github.io/rfid-ziotc-docs/other_cloud_support/TCPIP/RM.html#generate-endpoint-configuration-for-tcpip-nonsecure-mode).

This folder uses REST `PUT /cloud/cloudConfig` (same idea as Zebra “generate endpoint + map to data”).

---

## Scenario

**Warehouse PC app needs live tags from Dock 1 over plain TCP.**

1. Reader listens on a TCP port (example `8081`).
2. Your PC app connects to that port.
3. When tags are read, the reader pushes JSON events to your app.

```text
YOUR PC / APP                         READER
─────────────                         ──────
TCP client  ──── connect ──────────→  listens on tcpipport (e.g. 8081)
            ←─── tag event JSON ───   type: tcpip-server
```

---

## Folder layout

```text
TCP_simple_setup/
├── SIMPLE_TCP_SETUP.md          ← this guide (follow the steps below)
├── RUN_CLIENT_ON_ANOTHER_PC.md  ← reader on a different machine's network
├── TAG_DASHBOARD.md             ← view JSON events in a browser, not a terminal
├── config/
│   └── 01_data_tcpip_server.json
├── tcp_client_test.py           ← receive tags on your PC
├── tcp_dashboard.py             ← same, but as a live JSON web page
├── run_tcp_client.ps1           ← one-command client start
└── requirements.txt             ← Python stdlib only
```

---

## 0) Collect these first

Fill this before you start:

| Item | Your value | Example |
|---|---|---|
| Reader IP | _______________ | `192.168.1.40` |
| Reader login | user / password | as configured on reader |
| TCP port | _______________ | `8081` |
| PC and reader on same LAN? | yes / no | yes |

Also need on the PC:

- Python 3 (`py` or `python` on PATH)
- Postman, curl, or your usual REST tool for reader APIs

No certificates for this simple path (`enableSecurity: false`).

---

## 1) Open the TCP config file

Open:

[`config/01_data_tcpip_server.json`](./config/01_data_tcpip_server.json)

You should see something like:

```json
{
  "endpointConfig": {
    "data": {
      "event": {
        "connections": [
          {
            "name": "DATA_TCP",
            "type": "tcpip-server",
            "options": {
              "enableSecurity": false,
              "tcpipport": "8081"
            }
          }
        ]
      }
    }
  }
}
```

**What this means**

| Field | Meaning |
|---|---|
| `type: tcpip-server` | Reader will **listen** for TCP clients |
| `tcpipport: "8081"` | Port the reader opens |
| `enableSecurity: false` | Plain TCP (no TLS) for lab |

**Edit if needed**

- Change `"8081"` only if that port is already used on the reader.
- Keep `enableSecurity` as `false` for this simple path.

Optional customer-story file (same idea):  
[`../PUT_cloud_cloudConfig/03_customer_scenarios/data_plane/23_scenario_tags_to_local_tcp_app.json`](../PUT_cloud_cloudConfig/03_customer_scenarios/data_plane/23_scenario_tags_to_local_tcp_app.json)

---

## 2) Login to the reader (REST)

Use your normal reader login so you have a session (Postman collection / Web UI session / etc.).

Example shape (adjust to your API pack):

```text
POST https://<READER_IP>/cloud/login
```

(or the login call your Postman environment already uses)

**Success:** you get a session / cookie / token you can use for the next PUTs.

---

## 3) Apply the TCP data config

Send the JSON from step 1 to the reader:

```text
PUT https://<READER_IP>/cloud/cloudConfig
Content-Type: application/json

<body = config/01_data_tcpip_server.json>
```

**What happens**

- Reader updates **only** `endpointConfig.data.event` (selective merge).
- Data plane becomes `tcpip-server` on your chosen port.
- Other planes (control/management) stay as they were if you did not send them.

**Success checks**

- HTTP response OK (typically `200`).
- Optional: `GET /cloud/cloudConfig` and confirm `type` is `tcpip-server` and `tcpipport` matches.

**If it fails**

- Confirm login/session is valid.
- Confirm JSON is valid and body is exactly the file content.
- Check reader syslog / response message.

---

## 4) Start the TCP client on your PC

The reader is listening. Your PC must **connect to the reader**.

> **Reader not reachable from this PC?**  
> If the reader is on another machine's network, run the client there instead:
> [`RUN_CLIENT_ON_ANOTHER_PC.md`](./RUN_CLIENT_ON_ANOTHER_PC.md)

### Option A — helper script

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\examples\system_testing\TCP_simple_setup
.\run_tcp_client.ps1 -ReaderIp 192.168.1.40 -Port 8081
```

Replace `192.168.1.40` with **your** reader IP.  
Replace `8081` if you changed `tcpipport` in the JSON.

### Option B — Python directly

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\examples\system_testing\TCP_simple_setup
py -3 tcp_client_test.py --host 192.168.1.40 --port 8081
```

### Option C — browser JSON view instead of a terminal

```powershell
py -3 tcp_dashboard.py --host 192.168.1.40 --port 8081
```

Formatted JSON events at `http://localhost:8000/`. See [`TAG_DASHBOARD.md`](./TAG_DASHBOARD.md).

**What you should see**

```text
Connecting to 192.168.1.40:8081 ...
Connected. Waiting for tag events... (Ctrl+C to stop)
```

Leave this window open.

**If connection is refused / times out**

1. Confirm step 3 succeeded (`tcpip-server` active).
2. Confirm reader IP and port.
3. Confirm PC and reader are on the same LAN.
4. Check firewall on PC/reader for that port.
5. Retry after reader finish applying config (wait a few seconds).

Optional: keep retrying with:

```powershell
.\run_tcp_client.ps1 -ReaderIp 192.168.1.40 -Port 8081 -Reconnect
```

---

## 5) Start reading on the reader

With the TCP client still connected:

```text
PUT https://<READER_IP>/cloud/start
```

(or your usual start / enroll / connect flow for IoT Connector)

**What happens**

- Reader starts the radio / inventory path that produces tag events.
- Events are sent out the data connection (`tcpip-server`) to your connected client.

**Success:** start API returns OK.

---

## 6) Present a tag and verify

1. Present an RFID tag to the reader antenna.
2. Watch the TCP client window on the PC.
3. You should see tag event JSON lines print there.

**Done when:** at least one tag event appears in the client.

**If no events**

- Confirm step 4 still shows “Connected”.
- Confirm step 5 start succeeded.
- Confirm antenna/mode/power are configured for reading.
- Confirm data plane is still `tcpip-server` (not overwritten by another cloudConfig PUT).

---

## End-to-end order (quick)

```text
1. Edit config/01_data_tcpip_server.json   (port if needed)
2. Login to reader
3. PUT /cloud/cloudConfig                  (TCP config body)
4. Run run_tcp_client.ps1 -ReaderIp ...   (keep window open)
5. PUT /cloud/start
6. Present tag → see JSON in client
```

---

## Rules / tips

- Only **one** `tcpip-server` or `WEBSOCKET` on data at a time.
- Direction: **app → reader** (client connects; reader listens).
- This is **not** like MQTT where the reader connects out to a broker.
- Do not start the client before cloudConfig is applied (or use `-Reconnect`).
- Secure TCP (TLS + certs) is a later step — see below.

---

## Secure TCP (later)

When nonsecure works, follow the TLS steps here:

**[`SIMPLE_TCP_SECURE_SETUP.md`](./SIMPLE_TCP_SECURE_SETUP.md)**

Config sample: [`config/02_data_tcpip_server_secure.json`](./config/02_data_tcpip_server_secure.json)

Zebra: [TCPIP secure mode](https://zebradevs.github.io/rfid-ziotc-docs/other_cloud_support/TCPIP/RM.html#import-certificates-and-generate-endpoint-configuration-for-tcpip-secure-mode).

---

## Worksheet

```text
Reader IP: ____________________
tcpipport: ____________________ (default 8081)
Step 1 config edited: yes / no
Step 2 login OK: yes / no
Step 3 PUT cloudConfig OK: yes / no
Step 4 TCP client connected: yes / no
Step 5 PUT /cloud/start OK: yes / no
Step 6 tag events received: yes / no
```

---

## Related

| Resource | Path |
|---|---|
| Browser JSON view | [`TAG_DASHBOARD.md`](./TAG_DASHBOARD.md) |
| Run client on another PC | [`RUN_CLIENT_ON_ANOTHER_PC.md`](./RUN_CLIENT_ON_ANOTHER_PC.md) |
| This lab config (nonsecure) | [`config/01_data_tcpip_server.json`](./config/01_data_tcpip_server.json) |
| Secure TCP guide | [`SIMPLE_TCP_SECURE_SETUP.md`](./SIMPLE_TCP_SECURE_SETUP.md) |
| Secure config | [`config/02_data_tcpip_server_secure.json`](./config/02_data_tcpip_server_secure.json) |
| Connection-type sample | [`../PUT_cloud_cloudConfig/02_connection_types/03_data_tcpip_server.json`](../PUT_cloud_cloudConfig/02_connection_types/03_data_tcpip_server.json) |
| Customer scenario | [`../PUT_cloud_cloudConfig/03_customer_scenarios/data_plane/23_scenario_tags_to_local_tcp_app.json`](../PUT_cloud_cloudConfig/03_customer_scenarios/data_plane/23_scenario_tags_to_local_tcp_app.json) |
| AWS simple setup | [`../AWS_simple_setup/SIMPLE_AWS_SETUP.md`](../AWS_simple_setup/SIMPLE_AWS_SETUP.md) |



Updated with full numbered steps in:

`examples/system_testing/TCP_simple_setup/SIMPLE_TCP_SETUP.md`

| Step | What to do |
|---|---|
| 0 | Collect reader IP + port |
| 1 | Edit `config/01_data_tcpip_server.json` |
| 2 | Login to reader |
| 3 | `PUT /cloud/cloudConfig` |
| 4 | Run `run_tcp_client.ps1` |
| 5 | `PUT /cloud/start` |
| 6 | Present tag → verify JSON |

Each step includes what to send, what success looks like, and what to check if it fails. `HOW_TO_TCPIP_DATA.md` has a short summary that points to this guide.