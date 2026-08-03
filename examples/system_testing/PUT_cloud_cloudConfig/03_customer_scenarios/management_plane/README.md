# Management plane stories

Management has two endpoints:

| Endpoint | Path | Purpose |
|---|---|---|
| Management events | `management.event` | Heartbeats / errors / warnings out |
| Management cmd/rsp | `management.commandResponse` | Cloud management commands in / responses out |

## Connection types

| type | Events | Cmd/rsp | Notes |
|---|---|---|---|
| `mqtt` | `31`, `33` | `32`, `34` | Lab / site broker |
| `mqtt-Azure` | `35` | `36` | Azure IoT Hub |
| `mqtt-AWS` | `37` | `38` | AWS IoT Core |
| `mqtt` + TLS | see `01_channels/09`, `10` | | secure broker |
| `mqtt-Azure` (channel) | `01_channels/15` | `01_channels/16` | one plane at a time |
| `mqtt-AWS` (channel) | `01_channels/17` | `01_channels/18` | one plane at a time |
| AWS / Azure installed cert | `01_channels/27`–`30` | | `installedCertificateName` |

## Files

| File | Story | type |
|---|---|---|
| `31_scenario_fleet_management_events.json` | Fleet heartbeats to MQTT | `mqtt` |
| `32_scenario_management_cmd_with_local_rest.json` | Mgmt commands + local REST | `mqtt` |
| `33_scenario_management_events_mqtt.json` | Management events — MQTT | `mqtt` |
| `34_scenario_management_cmd_mqtt.json` | Management cmd/rsp — MQTT | `mqtt` |
| `35_scenario_management_events_azure.json` | Management events — Azure | `mqtt-Azure` |
| `36_scenario_management_cmd_azure.json` | Management cmd/rsp — Azure | `mqtt-Azure` |
| `37_scenario_management_events_aws.json` | Management events — AWS | `mqtt-AWS` |
| `38_scenario_management_cmd_aws.json` | Management cmd/rsp — AWS | `mqtt-AWS` |

## Before Azure / AWS tests

1. Edit hub / IoT endpoint, device / clientId, topics  
2. Install CA + device cert (`PUT_cloud_certificates/`, see `HOW_TO_AWS_AZURE.md`)  
3. Set real cert paths / SAS (do not commit secrets)  
4. `PUT /cloud/cloudConfig` → verify with cloud console
