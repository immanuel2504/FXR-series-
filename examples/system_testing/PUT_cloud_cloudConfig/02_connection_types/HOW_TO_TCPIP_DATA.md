# How to push tag data over TCP

Full step-by-step lab guide (same style as AWS simple setup):

**[`../../TCP_simple_setup/SIMPLE_TCP_SETUP.md`](../../TCP_simple_setup/SIMPLE_TCP_SETUP.md)**

### Steps (summary)

| Step | Action |
|---|---|
| 0 | Collect reader IP + TCP port (`8081`) |
| 1 | Open `TCP_simple_setup/config/01_data_tcpip_server.json` (edit port if needed) |
| 2 | Login to reader (REST) |
| 3 | `PUT /cloud/cloudConfig` with that JSON |
| 4 | On PC: `.\run_tcp_client.ps1 -ReaderIp <READER_IP> -Port 8081` |
| 5 | `PUT /cloud/start` |
| 6 | Present a tag → events print in the TCP client |

### Quick commands

```powershell
cd examples\system_testing\TCP_simple_setup

# After PUT cloudConfig with config\01_data_tcpip_server.json:
.\run_tcp_client.ps1 -ReaderIp <READER_IP> -Port 8081
```

Samples in this cloudConfig pack:

- [`03_data_tcpip_server.json`](./03_data_tcpip_server.json)
- [`../03_customer_scenarios/data_plane/23_scenario_tags_to_local_tcp_app.json`](../03_customer_scenarios/data_plane/23_scenario_tags_to_local_tcp_app.json)
