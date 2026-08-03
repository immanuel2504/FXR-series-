# Full steps — how to use WebSocket testing

Use the browser app only. No Python script needed.

---

## What you need

| Item | Example |
|---|---|
| Reader IP | `192.168.1.40` |
| Same network as your PC | yes |
| REST access (Swagger / Postman) | bearer token after login |
| Browser | Chrome or Edge |
| Files | `04_data_websocket.json`, `websocket_dashboard.html` |

---

## Step 1 — Clear old TCP/WebSocket data link (if any)

Only **one** of `WEBSOCKET` or `tcpip-server` is allowed.

If you previously used TCP, clear data connections first:

- Body: `../01_channels/06_clear_data_connections.json`
- Method: `PUT`
- URL: `https://<READER_IP>/cloud/cloudConfig`

Expect success (empty string / 200).

---

## Step 2 — Enable WebSocket on the reader

- Body: `04_data_websocket.json`
- Method: `PUT`
- URL: `https://<READER_IP>/cloud/cloudConfig`
- Header: `Content-Type: application/json` + bearer auth

Expect success (empty string / 200).

---

## Step 3 — (For wss) Trust the reader certificate in Chrome

1. Open Chrome.
2. Go to: `https://<READER_IP>/`
3. If warning appears → **Advanced** → **Proceed** (accept certificate).

---

## Step 4 — Open the dashboard

```powershell
cd C:\Users\Admin\Desktop\FXR-Series\examples\system_testing\PUT_cloud_cloudConfig\02_connection_types
start websocket_dashboard.html
```

Or double-click `websocket_dashboard.html`.

---

## Step 5 — Connect

1. Enter reader IP (e.g. `192.168.1.40`)
2. Scheme: `wss (443)` first
3. Path: `/ws`
4. Click **Connect**
5. Status should become **Connected**

If connect fails → switch scheme to `ws (80)` → **Connect** again.

---

## Step 6 — Start reading tags

- Method: `PUT`
- URL: `https://<READER_IP>/cloud/start`

---

## Step 7 — Present a tag

Hold a tag in front of the antenna.  
Events appear in the dashboard live log.

---

## Step 8 — Stop when done

1. Click **Disconnect** in the dashboard.
2. Optional: `PUT /cloud/stop`

---

## Quick checklist

- [ ] Cleared old TCP if needed  
- [ ] `PUT /cloud/cloudConfig` with `04_data_websocket.json` → OK  
- [ ] Accepted `https://READER_IP/` cert (for wss)  
- [ ] Opened `websocket_dashboard.html`  
- [ ] Connected (`wss` or `ws` + `/ws`)  
- [ ] `PUT /cloud/start` → OK  
- [ ] Tag events show in the log  

---

## If it does not work

| Problem | Try |
|---|---|
| Connect fails on `wss` | Accept cert at `https://READER_IP/`, or use scheme `ws` |
| Connect refused | Confirm Step 2 succeeded; same network |
| Connected but no tags | `PUT /cloud/start`? Antenna/mode OK? Tag in range? |
| Conflict / 422 | Clear data connections, then apply WebSocket again |
