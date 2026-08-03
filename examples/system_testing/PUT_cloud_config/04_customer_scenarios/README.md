# Customer scenarios

```text
04_customer_scenarios/
├── leds_and_gpio/      lights, sensors, alarms
├── data_delivery/      where tag events go
└── reliability_ops/    batching, offline, fleet, recommission
```

## leds_and_gpio

| File | Story |
|---|---|
| `18_…dock_door_leds` | Amber while RF on, green when stopped |
| `19_…packing_tag_read_blink` | Blink on each tag |
| `20_…cloud_link_status_leds` | Green/red for cloud up/down |
| `21_…conveyor_gpi_interlock` | GPI drives GPO |
| `22_…alarm_gpo_on_cloud_lost` | Alarm output if cloud drops |
| `34_…led_only_when_radio_on` | Tag LED only if radio ongoing |

## data_delivery

| File | Story |
|---|---|
| `23_…day1_mqtt_plus_leds` | Day-1 MQTT + LEDs |
| `24_…wms_httpPost_bearer` | WMS HTTPS Bearer |
| `25_…wms_httpPost_basic` | WMS Basic auth |
| `26_…mqtt_tls_secure` | Production TLS MQTT |
| `30_…mqtt_and_http_backup` | MQTT + HTTP backup |
| `31_…local_tcp_listener` | On-prem TCP client |
| `32_…operator_websocket_dashboard` | Ops WebSocket UI |

## reliability_ops

| File | Story |
|---|---|
| `27_…high_volume_batching` | Fast conveyor batching |
| `28_…flaky_wan_retention` | Keep events while offline |
| `29_…mqtt_with_dataAck` | ACK before marking delivered |
| `33_…fleet_heartbeat` | Fleet health heartbeat |
| `35_…recommission_…md` | Move reader to new site (steps) |
