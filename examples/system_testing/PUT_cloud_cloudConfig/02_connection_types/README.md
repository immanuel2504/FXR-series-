# Data.event connection types

All files update **only** `endpointConfig.data.event`.

| File | type |
|---|---|
| `01_data_mqtt.json` | mqtt |
| `02_data_httpPost.json` | httpPost (`NONE`) |
| `03_data_tcpip_server.json` | tcpip-server |
| `04_data_websocket.json` | WEBSOCKET |
| `05_data_mqtt_aws.json` | mqtt-AWS |
| `06_data_mqtt_azure.json` | mqtt-Azure |
| `07_data_mqtt_tls.json` | mqtt + ssl |
| `08_data_httpPost_basic.json` | httpPost (`BASIC`) |
| `09_data_httpPost_bearer.json` | httpPost (`BEARER`) |

Only one WEBSOCKET or tcpip-server at a time.

## WebSocket test (browser only)

Full steps: [WEBSOCKET_HOW_TO_USE.md](./WEBSOCKET_HOW_TO_USE.md)

```powershell
start websocket_dashboard.html
```

Enter reader IP → **Connect** → `PUT /cloud/start` → present a tag.
