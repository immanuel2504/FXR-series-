# Control plane stories

Control has one endpoint:

| Endpoint | Path | Purpose |
|---|---|---|
| Control cmd/rsp | `control.commandResponse` | Start/stop/mode commands in / responses out (+ `enableLocalRest`) |

## Connection types

| type | Scenario files | Channel files (`01_channels/`) |
|---|---|---|
| `mqtt` (plain) | `11`, `15` | `01` |
| `mqtt` + TLS (files) | `16` | `07` |
| `mqtt` + TLS (installed cert) | — | `12` |
| `mqtt-Azure` | `14` | `19` |
| `mqtt-Azure` + installed cert | — | `21` |
| `mqtt-AWS` | `13` | `20` |
| `mqtt-AWS` + installed cert | — | `22` |
| Local REST only toggle | — | `05` |
| Cloud-only lock (`enableLocalRest: false`) | `12` | — |

## Files

| File | Story | type |
|---|---|---|
| `11_scenario_local_rest_plus_mqtt_control.json` | Local REST + cloud MQTT control | `mqtt` |
| `12_scenario_cloud_only_control_no_local_rest.json` | Cloud control only | `mqtt` + TLS |
| `13_scenario_control_aws_iot.json` | Control via AWS IoT | `mqtt-AWS` |
| `14_scenario_control_azure_iot.json` | Control via Azure IoT Hub | `mqtt-Azure` |
| `15_scenario_control_mqtt.json` | Control — standard MQTT | `mqtt` |
| `16_scenario_control_mqtt_tls.json` | Control — MQTT TLS | `mqtt` + TLS |

## Before Azure / AWS tests

1. Edit hub / IoT endpoint, device / clientId, topics  
2. Install CA + device cert (`PUT_cloud_certificates/`)  
3. Set real cert paths or `installedCertificateName` (do not commit secrets)  
4. `PUT /cloud/cloudConfig` → test start/stop from cloud  
