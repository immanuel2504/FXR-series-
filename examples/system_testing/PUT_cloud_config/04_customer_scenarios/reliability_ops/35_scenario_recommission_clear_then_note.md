# Recommission scenario (2 steps)

When moving a reader to a new site:

1. Clear old data connections:
   - `../../02_data_connections/12_data_clear_connections.json`
2. Apply new site MQTT + LEDs:
   - `../data_delivery/23_scenario_day1_mqtt_plus_leds.json` (edit host/topic first)

Optional:
3. Fleet heartbeat: `33_scenario_fleet_heartbeat.json` (this folder)
4. WAN retention: `28_scenario_flaky_wan_retention.json` (this folder) if the link is unreliable
