# Channel coverage matrix

Supported types (YAML): `mqtt`, `mqtt-AWS`, `mqtt-Azure`, `httpPost`, `WEBSOCKET`, `tcpip-server`

| Plane | mqtt | mqtt TLS | installed cert | mqtt-AWS | AWS installed | mqtt-Azure | Azure installed | clear / flags |
|---|---|---|---|---|---|---|---|---|
| **control** cmd/rsp | `01` | `07` | `12` | `20` | `22` | `19` | `21` | `05` true, `31` false, `34` clear |
| **data** event | `02` | `08` | `11` | `23` | `25` | `24` | `26` | `06` clear |
| **mgmt** event | `03` | `09` | `13` | `17` | `27` | `15` | `29` | `33` clear |
| **mgmt** cmd/rsp | `04` | `10` | `14` | `18` | `28` | `16` | `30` | `32` false |

## Data-only transports (see `02_connection_types/`)

| type | File |
|---|---|
| `httpPost` NONE | `02` |
| `httpPost` BASIC | `08` |
| `httpPost` BEARER | `09` |
| `tcpip-server` | `03` |
| `WEBSOCKET` | `04` |
| `mqtt` TLS | `07` |

`httpPost` / `WEBSOCKET` / `tcpip-server` are typically **data.event** only in practice (live tag delivery).
