# Data plane stories

| File | Story | type |
|---|---|---|
| `21_scenario_tags_to_site_mqtt.json` | Site MQTT for tag events | `mqtt` |
| `22_scenario_tags_to_wms_http.json` | WMS webhook | `httpPost` |
| `23_scenario_tags_to_local_tcp_app.json` | On-prem TCP listener | `tcpip-server` — lab pack: [`../../../TCP_simple_setup/SIMPLE_TCP_SETUP.md`](../../../TCP_simple_setup/SIMPLE_TCP_SETUP.md) |
| `24_scenario_tags_mqtt_with_retention.json` | Flaky WAN retention | `mqtt` |
| `25_scenario_tags_mqtt_and_http.json` | Primary MQTT + HTTP backup | `mqtt` + `httpPost` |
| `26_scenario_tags_to_aws_iot.json` | Tags to AWS IoT Core | `mqtt-AWS` |
| `27_scenario_tags_to_azure_iot.json` | Tags to Azure IoT Hub | `mqtt-Azure` |
| `28_scenario_tags_to_websocket_dashboard.json` | Live WebSocket dashboard | `WEBSOCKET` |
