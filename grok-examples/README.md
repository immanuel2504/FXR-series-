# FXR90 REST API — Grok example pack

Generated 2026-08-07 from `FXR90-rest-api.yaml`.

Priorities come from `docs-examples-audit/FXR90-REST-API-Examples-Audit-Grok.xlsx` (Present but Improve, Single Missing, Nice-to-Have Multi).

- **52** endpoint folders covering all 73 operations
- **121** examples exported from the spec as-is
- **84** proposed examples / parameter files (Grok gaps)
- **6** exported examples fail schema validation (pre-existing spec defects)

## Layout

One folder per endpoint path. Inside each endpoint, **GET and PUT are separate subfolders**:

```
grok-examples/
  cloud-app-led/
    README.md
    _manifest.json
    GET/
      response.200.default_state.PROPOSED.json
    PUT/
      request.set_appled.json
      request.set_appled_off.PROPOSED.json
```

Filename grammar inside a method folder: `direction[.code].example_name[.PROPOSED].json`.

## How this differs from opus-examples

| Focus | Grok pack | Opus pack |
|---|---|---|
| Source | Grok Excel audit | Opus structural validation audit |
| Extra emphasis | cloudConfig MQTT/AWS/Azure/httpPost; GET mode per type; status running | Schema defects called out; empty-string response grouping |
| Schema corrections | Fixes Grok suggestions that would not validate (timezone, preSelection) | Same corrections applied |

## Grok suggestions corrected against the schema

| Audit suggestion | Why it was adjusted |
|---|---|
| GET timeZone `Asia/Kolkata` | Not in enum — use `(GMT+05:30) Chennai, Kolkata, Mumbai, New Delhi` |
| GET preSelection `true` | GET enum is `enabled`/`disabled` (PUT uses boolean) |
| Replace setdataToRG `{}` | Schema forbids any properties (`maxProperties: 0`) |

## Workflow

1. Open an endpoint folder and read `README.md`.
2. `curl -d @file.json` against a reader (snippet in each README).
3. Paste confirmed payloads into `FXR90-rest-api.yaml` `examples:` (drop `.PROPOSED`).
4. `python validate_pack.py` to confirm.

## Known spec defects (exported, not papered over)

- `IPV6.prefix` typed string vs integer `64` — see `cloud-network/README.md`
- GET `/cloud/config` GPIO-LED oneOf — see `cloud-config/README.md`

## Endpoint index

| Folder | Endpoint | Methods | In spec | Proposed | Invalid | Note |
|---|---|---|---|---|---|---|
| [`cloud-app-led`](./cloud-app-led/) | `/cloud/app-led` | GET, PUT | 1 | 4 |  |  |
| [`cloud-apps`](./cloud-apps/) | `/cloud/apps` | GET | 1 | 0 |  |  |
| [`cloud-apps-install`](./cloud-apps-install/) | `/cloud/apps/install` | PUT | 1 | 2 |  |  |
| [`cloud-apps-appname-autostart`](./cloud-apps-appname-autostart/) | `/cloud/apps/{appname}/autostart` | PUT | 2 | 1 |  |  |
| [`cloud-apps-appname-pass-through`](./cloud-apps-appname-pass-through/) | `/cloud/apps/{appname}/pass-through` | PUT | 1 | 4 |  |  |
| [`cloud-apps-appname-start`](./cloud-apps-appname-start/) | `/cloud/apps/{appname}/start` | PUT | 1 | 2 |  |  |
| [`cloud-apps-appname-stop`](./cloud-apps-appname-stop/) | `/cloud/apps/{appname}/stop` | PUT | 1 | 2 |  |  |
| [`cloud-apps-appname-uninstall`](./cloud-apps-appname-uninstall/) | `/cloud/apps/{appname}/uninstall` | PUT | 1 | 2 |  |  |
| [`cloud-ble-config`](./cloud-ble-config/) | `/cloud/ble-config` | PUT, GET | 6 | 1 |  |  |
| [`cloud-cacertificates`](./cloud-cacertificates/) | `/cloud/caCertificates` | GET | 1 | 0 |  |  |
| [`cloud-cacertificates-caname`](./cloud-cacertificates-caname/) | `/cloud/caCertificates/{caname}` | PUT, DELETE | 1 | 2 |  |  |
| [`cloud-cablelosscompensation`](./cloud-cablelosscompensation/) | `/cloud/cableLossCompensation` | GET, PUT | 2 | 1 |  |  |
| [`cloud-certificates`](./cloud-certificates/) | `/cloud/certificates` | GET, PUT | 1 | 5 |  |  |
| [`cloud-certificates-certname`](./cloud-certificates-certname/) | `/cloud/certificates/{certname}` | PUT, DELETE | 1 | 2 |  |  |
| [`cloud-cloudconfig`](./cloud-cloudconfig/) | `/cloud/cloudConfig` | PUT | 1 | 4 |  | see README |
| [`cloud-config`](./cloud-config/) | `/cloud/config` | GET, PUT | 13 | 1 | 1 | see README |
| [`cloud-esimconfig`](./cloud-esimconfig/) | `/cloud/eSimConfig` | GET, PUT | 3 | 2 |  |  |
| [`cloud-gpi`](./cloud-gpi/) | `/cloud/gpi` | GET | 0 | 2 |  |  |
| [`cloud-gpo`](./cloud-gpo/) | `/cloud/gpo` | GET, PUT | 1 | 4 |  |  |
| [`cloud-hostname`](./cloud-hostname/) | `/cloud/hostName` | GET, PUT | 1 | 2 |  | see README |
| [`cloud-impinjgen2x`](./cloud-impinjgen2x/) | `/cloud/impinjGen2X` | GET, PUT | 18 | 0 |  |  |
| [`cloud-localrestlogin`](./cloud-localrestlogin/) | `/cloud/localRestLogin` | GET | 0 | 1 |  |  |
| [`cloud-logs`](./cloud-logs/) | `/cloud/logs` | GET, PUT | 2 | 2 |  |  |
| [`cloud-logs-rclog`](./cloud-logs-rclog/) | `/cloud/logs/RcLog` | GET | 0 | 1 |  |  |
| [`cloud-logs-rgerrorlog`](./cloud-logs-rgerrorlog/) | `/cloud/logs/RgErrorLog` | GET | 0 | 1 |  |  |
| [`cloud-logs-rgwarninglog`](./cloud-logs-rgwarninglog/) | `/cloud/logs/RgWarningLog` | GET | 0 | 1 |  |  |
| [`cloud-logs-radiopacketlog`](./cloud-logs-radiopacketlog/) | `/cloud/logs/radioPacketLog` | GET, DELETE | 0 | 1 |  |  |
| [`cloud-logs-syslog`](./cloud-logs-syslog/) | `/cloud/logs/syslog` | GET, DELETE | 0 | 1 |  |  |
| [`cloud-mode`](./cloud-mode/) | `/cloud/mode` | GET, PUT | 6 | 7 |  | see README |
| [`cloud-network`](./cloud-network/) | `/cloud/network` | GET, PUT | 22 | 0 | 5 | see README |
| [`cloud-networkinterfaces`](./cloud-networkinterfaces/) | `/cloud/networkInterfaces` | GET | 1 | 0 |  |  |
| [`cloud-ntpserver`](./cloud-ntpserver/) | `/cloud/ntpServer` | GET, PUT | 2 | 2 |  |  |
| [`cloud-os`](./cloud-os/) | `/cloud/os` | PUT | 1 | 3 |  |  |
| [`cloud-pass-through`](./cloud-pass-through/) | `/cloud/pass-through` | PUT | 2 | 2 |  |  |
| [`cloud-preselection`](./cloud-preselection/) | `/cloud/preSelection` | GET, PUT | 1 | 4 |  | see README |
| [`cloud-readpoints`](./cloud-readpoints/) | `/cloud/readPoints` | GET | 1 | 0 |  |  |
| [`cloud-readercapabilities`](./cloud-readercapabilities/) | `/cloud/readerCapabilities` | GET | 1 | 0 |  |  |
| [`cloud-readerlocation`](./cloud-readerlocation/) | `/cloud/readerLocation` | GET | 0 | 2 |  |  |
| [`cloud-reboot`](./cloud-reboot/) | `/cloud/reboot` | PUT | 0 | 1 |  |  |
| [`cloud-region`](./cloud-region/) | `/cloud/region` | GET, PUT | 2 | 3 |  |  |
| [`cloud-revertbackos`](./cloud-revertbackos/) | `/cloud/revertbackOS` | PUT | 1 | 0 |  | see README |
| [`cloud-setdatatorg`](./cloud-setdatatorg/) | `/cloud/setdataToRG` | PUT | 1 | 0 |  | see README |
| [`cloud-stack-led`](./cloud-stack-led/) | `/cloud/stack-led` | GET, PUT | 2 | 3 |  |  |
| [`cloud-start`](./cloud-start/) | `/cloud/start` | PUT | 6 | 0 |  |  |
| [`cloud-status`](./cloud-status/) | `/cloud/status` | GET | 1 | 1 |  |  |
| [`cloud-stop`](./cloud-stop/) | `/cloud/stop` | PUT | 4 | 0 |  |  |
| [`cloud-supportedregionlist`](./cloud-supportedregionlist/) | `/cloud/supportedRegionList` | GET | 1 | 0 |  |  |
| [`cloud-supportedstandardlist`](./cloud-supportedstandardlist/) | `/cloud/supportedStandardList` | GET | 1 | 1 |  |  |
| [`cloud-timezone`](./cloud-timezone/) | `/cloud/timeZone` | GET, PUT | 1 | 4 |  | see README |
| [`cloud-updatepassword`](./cloud-updatepassword/) | `/cloud/updatePassword` | PUT | 2 | 0 |  |  |
| [`cloud-version`](./cloud-version/) | `/cloud/version` | GET | 1 | 0 |  |  |
| [`cloud-wifinetworks`](./cloud-wifinetworks/) | `/cloud/wifiNetworks` | GET | 1 | 0 |  |  |
