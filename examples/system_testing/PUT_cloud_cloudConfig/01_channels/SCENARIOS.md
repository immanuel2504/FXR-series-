# Channel scenarios — `PUT /cloud/cloudConfig`

Shared story: **Dock 1 reader**, lab broker `10.0.0.50:1883`. Each file updates **one plane only**; omitted planes stay unchanged.

---

### `01_control_commandResponse_mqtt.json`

**Setup:** Reader is on the LAN. Warehouse cloud will send start/stop/mode over MQTT. Local Swagger should still work.

**Problem:** No control cloud link yet — only local REST.

**What they send:** this file (`enableLocalRest: true` + MQTT ctrl connection).

**What happens:**
1. Reader connects as `fxr90-lab-ctrl`.
2. Subscribes to `fxr90-lab/cmd`, publishes responses on `fxr90-lab/rsp`.
3. Cloud can send control commands; laptop can still use local REST.
4. Data/management planes are not touched.

**In one line:** wire cloud control MQTT while keeping local REST.

---

### `02_data_event_mqtt.json`

**Setup:** Control may already work. Tags must reach WMS over MQTT.

**Problem:** Tag events are not leaving the reader to the cloud.

**What they send:** this file (data.event MQTT + retention).

**What happens:**
1. Reader connects as `fxr90-lab-data`.
2. Publishes tag events on `fxr90-lab/tevents`.
3. If the broker drops, retention buffers events and replays with throttle.
4. Control/management stay as they were.

**In one line:** turn on tag-event delivery to MQTT.

---

### `03_management_event_mqtt.json`

**Setup:** Ops wants heartbeats / errors / warnings in the NOC dashboard.

**Problem:** Management events are not published anywhere.

**What they send:** this file (management.event MQTT).

**What happens:**
1. Reader connects as `fxr90-lab-mevents`.
2. Publishes management events on `fxr90-lab/mevents`.
3. NOC can monitor reader health without using the data tag topic.
4. Control and data planes stay unchanged.

**In one line:** stream management/heartbeat events to MQTT.

---

### `04_management_commandResponse_mqtt.json`

**Setup:** Central ops needs to send management commands (not inventory start/stop) over MQTT.

**Problem:** No management command/response channel yet.

**What they send:** this file (`enableLocalRest: true` + MQTT mgmt cmd).

**What happens:**
1. Reader connects as `fxr90-lab-mcmd`.
2. Subscribes to `fxr90-lab/mcmd`, publishes responses on `fxr90-lab/mrsp`.
3. Local REST for management remains allowed.
4. Control and data planes stay unchanged.

**In one line:** wire management cmd/rsp MQTT with local REST still on.

---

### `05_control_enableLocalRest_true.json`

**Setup:** Reader at Dock 1 is already talking to the cloud over MQTT for tags. Ops later set `enableLocalRest: false` so only the cloud can send control commands (start/stop/mode). That locks out Swagger/Postman on the LAN.

**Problem:** A tech is on site. The cloud app is down, but they need to start the reader and check reads before the truck leaves.

**What they send:** this file — `enableLocalRest: true` with `connections: []`.

**What happens:**
1. Local REST turns back on and stays in cloud config.
2. Existing cloud connections are left alone (this body only touches that flag / empty list on control).
3. Tech can `PUT /cloud/start` from a laptop on the same network.
4. When cloud is healthy again, both local REST and cloud control can work together.

**In one line:** use this when the reader is cloud-ready but you still need a laptop on the floor to control it.

---

### `06_clear_data_connections.json`

**Setup:** Dock 1 publishes tags to MQTT. Control MQTT still works for start/stop.

**Problem:** You’re changing the WMS endpoint. You don’t want old tags still going to the wrong broker while you reconfigure.

**What they send:** this file — `data.event.connections: []`.

**What happens:**
1. All data-plane cloud connections are removed.
2. Tag reads no longer leave the reader over cloud data.
3. Control/management (if already set) are untouched.
4. Later you `PUT` a new `02_data_event_mqtt.json` (or equivalent) when the new endpoint is ready.

**In one line:** stop tag delivery to the cloud without tearing down the whole cloudConfig.

---

---

### Secure TLS — cert files on disk (`07`–`10`)

**Setup:** Production broker on `mqtt.example.com:8883` (`ssl`). PEM key/cert files live under `/data/certs/`.

**Problem:** Lab plain MQTT (`1883` / `tcp`) is not allowed on the live network.

**What they send:** `07` control, `08` data, `09` management events, `10` management cmd/rsp.

**In one line:** same channel planes as `01`–`04`, but over TLS using file paths.

---

### Secure TLS — certificate already installed (`11`–`14`)

Full steps: [../HOW_TO_USE_INSTALLED_CERTIFICATE.md](../HOW_TO_USE_INSTALLED_CERTIFICATE.md)

**In one line:** use `installedCertificateName` + `installedCertificateType` when the cert is already on the reader (no key/crt paths).

---

## Suggested test order (Dock 1 day-one)

**Lab (no TLS)**  
1. `01` — control MQTT + local REST  
2. `02` — data tags to MQTT  
3. `03` — management events  
4. `04` — management cmd/rsp  
5. `05` — (optional) re-enable local REST after a lockout test  
6. `06` — (optional) clear data before swapping the tag endpoint  

**Production secure — files on disk**  
1. Place CA/client PEM under `/data/certs/` (or install via certificates APIs)  
2. `07` → `08` → `09` → `10` (edit host + paths)  

**Production secure — cert already installed**  
1. `GET /cloud/certificates` → note `name` + `type`  
2. Edit `installedCertificateName` in `11`–`14`  
3. `11` / `12` / `13` / `14` one plane at a time  

---

### Management Azure (`15`–`16`) and AWS (`17`–`18`)

**Setup:** Fleet NOC is on Azure IoT Hub or AWS IoT Core.

**What they send:**
- `15` / `17` — `management.event` (`mqtt-Azure` / `mqtt-AWS`)
- `16` / `18` — `management.commandResponse` (`mqtt-Azure` / `mqtt-AWS`)

**In one line:** same management planes as `03`/`04`, but cloud IoT connection types.

More stories: `03_customer_scenarios/management_plane/` (`33`–`38` mqtt + Azure + AWS).

---

### Control Azure / AWS (`19`–`22`)

**Setup:** Start/stop/mode must come from Azure IoT Hub or AWS IoT Core (not only a lab MQTT broker).

**What they send:**
- `19` — control `mqtt-Azure` (cert file paths)
- `20` — control `mqtt-AWS` (cert file paths)
- `21` — control `mqtt-Azure` with `installedCertificateName`
- `22` — control `mqtt-AWS` with `installedCertificateName`

**In one line:** same control plane as `01`/`07`, but Azure or AWS connection types.

More stories: `03_customer_scenarios/control_plane/` (`13`–`16`).  


