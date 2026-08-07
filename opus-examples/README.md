# FXR90 REST API - Opus example pack

Generated 2026-08-07 from `FXR90-rest-api.yaml`.

- **52** endpoint folders covering all 73 operations
- **121** examples exported from the spec as-is
- **60** proposed examples and parameter files added for the gaps
- **6** exported examples fail schema validation (all are pre-existing spec defects)

## Layout

One folder per endpoint path. Both methods on a path share a folder, so filenames carry
the method:

```
opus-examples/
  cloud-mode/
    README.md                                  what is here and what to fix
    _manifest.json                             machine-readable index
    GET.response.200.inline.json               exported from the spec
    PUT.request.set_mode.json                  exported from the spec
    PUT.request.set_mode_PORTAL.PROPOSED.json  new - paste into the YAML
```

Filename grammar: `METHOD.direction[.code].example_name[.PROPOSED].json`.
Files ending in `.PROPOSED.json` are new; everything else is already in the document.

## Workflow

1. Pick an endpoint folder and read its `README.md`.
2. Try the JSON against a reader with `curl -d @file.json` (see the folder README).
3. Once a payload is confirmed, copy it into `FXR90-rest-api.yaml` under the operation's
   `examples:` map, using the example name from the table and dropping `.PROPOSED`.
4. Re-run `python validate_pack.py` to confirm nothing regressed.

## Where the proposed examples came from

The audit in `docs-examples-audit/FXR90-REST-API-Examples-Audit-Opus.xlsx` found four
classes of gap; the proposed files address each one.

| Gap | Proposed files |
|---|---|
| 19 success responses declare a structured schema but ship no example | one or two response files per endpoint, including empty-state variants |
| `PUT /cloud/mode` demonstrates only SIMPLE and CUSTOM of five mode types | `set_mode_INVENTORY`, `set_mode_PORTAL`, `set_mode_CONVEYOR`, `set_mode_SIMPLE_minimal` |
| `os`, `apps/install` and `certificates` show one auth path each | BASIC/NONE, SCP, pinned-CA and inline-PEM variants |
| 9 operations have undocumented path/query parameters | `parameters.PROPOSED.json` per affected folder |

## Known spec defects these files do not paper over

Two defects need a schema change, not an example change. The exported examples keep their
original values so the mismatch stays visible:

- `IPV6.prefix` is typed `string` but every example supplies the integer `64`. Fix the
  schema (`type: integer`) - see `cloud-network/README.md`.
- `GetConfigResponse.GPIO-LED` is a single-alternative `oneOf` of `type: string`, so it
  cannot represent a configured GPIO-LED. Add `GPIOLEDConfig.v1` as a second alternative -
  see `cloud-config/README.md`.

## Endpoint index

| Folder | Endpoint | Methods | In spec | Proposed | Invalid | Note |
|---|---|---|---|---|---|---|
| [`cloud-app-led`](./cloud-app-led/) | `/cloud/app-led` | GET, PUT | 1 | 4 |  |  |
| [`cloud-apps`](./cloud-apps/) | `/cloud/apps` | GET | 1 | 0 |  |  |
| [`cloud-apps-install`](./cloud-apps-install/) | `/cloud/apps/install` | PUT | 1 | 2 |  |  |
| [`cloud-apps-appname-autostart`](./cloud-apps-appname-autostart/) | `/cloud/apps/{appname}/autostart` | PUT | 2 | 1 |  |  |
| [`cloud-apps-appname-pass-through`](./cloud-apps-appname-pass-through/) | `/cloud/apps/{appname}/pass-through` | PUT | 1 | 2 |  |  |
| [`cloud-apps-appname-start`](./cloud-apps-appname-start/) | `/cloud/apps/{appname}/start` | PUT | 1 | 1 |  |  |
| [`cloud-apps-appname-stop`](./cloud-apps-appname-stop/) | `/cloud/apps/{appname}/stop` | PUT | 1 | 1 |  |  |
| [`cloud-apps-appname-uninstall`](./cloud-apps-appname-uninstall/) | `/cloud/apps/{appname}/uninstall` | PUT | 1 | 1 |  |  |
| [`cloud-ble-config`](./cloud-ble-config/) | `/cloud/ble-config` | PUT, GET | 6 | 0 |  |  |
| [`cloud-cacertificates`](./cloud-cacertificates/) | `/cloud/caCertificates` | GET | 1 | 0 |  |  |
| [`cloud-cacertificates-caname`](./cloud-cacertificates-caname/) | `/cloud/caCertificates/{caname}` | PUT, DELETE | 1 | 1 |  |  |
| [`cloud-cablelosscompensation`](./cloud-cablelosscompensation/) | `/cloud/cableLossCompensation` | GET, PUT | 2 | 0 |  |  |
| [`cloud-certificates`](./cloud-certificates/) | `/cloud/certificates` | GET, PUT | 1 | 5 |  |  |
| [`cloud-certificates-certname`](./cloud-certificates-certname/) | `/cloud/certificates/{certname}` | PUT, DELETE | 1 | 1 |  |  |
| [`cloud-cloudconfig`](./cloud-cloudconfig/) | `/cloud/cloudConfig` | PUT | 1 | 0 |  |  |
| [`cloud-config`](./cloud-config/) | `/cloud/config` | GET, PUT | 13 | 1 | 1 | see README |
| [`cloud-esimconfig`](./cloud-esimconfig/) | `/cloud/eSimConfig` | GET, PUT | 3 | 2 |  |  |
| [`cloud-gpi`](./cloud-gpi/) | `/cloud/gpi` | GET | 0 | 2 |  |  |
| [`cloud-gpo`](./cloud-gpo/) | `/cloud/gpo` | GET, PUT | 1 | 4 |  |  |
| [`cloud-hostname`](./cloud-hostname/) | `/cloud/hostName` | GET, PUT | 1 | 1 |  | see README |
| [`cloud-impinjgen2x`](./cloud-impinjgen2x/) | `/cloud/impinjGen2X` | GET, PUT | 18 | 0 |  | see README |
| [`cloud-localrestlogin`](./cloud-localrestlogin/) | `/cloud/localRestLogin` | GET | 0 | 1 |  |  |
| [`cloud-logs`](./cloud-logs/) | `/cloud/logs` | GET, PUT | 2 | 2 |  |  |
| [`cloud-logs-rclog`](./cloud-logs-rclog/) | `/cloud/logs/RcLog` | GET | 0 | 1 |  |  |
| [`cloud-logs-rgerrorlog`](./cloud-logs-rgerrorlog/) | `/cloud/logs/RgErrorLog` | GET | 0 | 1 |  |  |
| [`cloud-logs-rgwarninglog`](./cloud-logs-rgwarninglog/) | `/cloud/logs/RgWarningLog` | GET | 0 | 1 |  |  |
| [`cloud-logs-radiopacketlog`](./cloud-logs-radiopacketlog/) | `/cloud/logs/radioPacketLog` | GET, DELETE | 0 | 1 |  |  |
| [`cloud-logs-syslog`](./cloud-logs-syslog/) | `/cloud/logs/syslog` | GET, DELETE | 0 | 1 |  |  |
| [`cloud-mode`](./cloud-mode/) | `/cloud/mode` | GET, PUT | 6 | 4 |  | see README |
| [`cloud-network`](./cloud-network/) | `/cloud/network` | GET, PUT | 22 | 0 | 5 | see README |
| [`cloud-networkinterfaces`](./cloud-networkinterfaces/) | `/cloud/networkInterfaces` | GET | 1 | 0 |  |  |
| [`cloud-ntpserver`](./cloud-ntpserver/) | `/cloud/ntpServer` | GET, PUT | 2 | 1 |  | see README |
| [`cloud-os`](./cloud-os/) | `/cloud/os` | PUT | 1 | 3 |  |  |
| [`cloud-pass-through`](./cloud-pass-through/) | `/cloud/pass-through` | PUT | 2 | 1 |  |  |
| [`cloud-preselection`](./cloud-preselection/) | `/cloud/preSelection` | GET, PUT | 1 | 4 |  |  |
| [`cloud-readpoints`](./cloud-readpoints/) | `/cloud/readPoints` | GET | 1 | 0 |  |  |
| [`cloud-readercapabilities`](./cloud-readercapabilities/) | `/cloud/readerCapabilities` | GET | 1 | 0 |  |  |
| [`cloud-readerlocation`](./cloud-readerlocation/) | `/cloud/readerLocation` | GET | 0 | 2 |  |  |
| [`cloud-reboot`](./cloud-reboot/) | `/cloud/reboot` | PUT | 0 | 0 |  |  |
| [`cloud-region`](./cloud-region/) | `/cloud/region` | GET, PUT | 2 | 2 |  |  |
| [`cloud-revertbackos`](./cloud-revertbackos/) | `/cloud/revertbackOS` | PUT | 1 | 0 |  | see README |
| [`cloud-setdatatorg`](./cloud-setdatatorg/) | `/cloud/setdataToRG` | PUT | 1 | 0 |  | see README |
| [`cloud-stack-led`](./cloud-stack-led/) | `/cloud/stack-led` | GET, PUT | 2 | 2 |  |  |
| [`cloud-start`](./cloud-start/) | `/cloud/start` | PUT | 6 | 0 |  | see README |
| [`cloud-status`](./cloud-status/) | `/cloud/status` | GET | 1 | 0 |  |  |
| [`cloud-stop`](./cloud-stop/) | `/cloud/stop` | PUT | 4 | 0 |  | see README |
| [`cloud-supportedregionlist`](./cloud-supportedregionlist/) | `/cloud/supportedRegionList` | GET | 1 | 0 |  |  |
| [`cloud-supportedstandardlist`](./cloud-supportedstandardlist/) | `/cloud/supportedStandardList` | GET | 1 | 1 |  |  |
| [`cloud-timezone`](./cloud-timezone/) | `/cloud/timeZone` | GET, PUT | 1 | 3 |  | see README |
| [`cloud-updatepassword`](./cloud-updatepassword/) | `/cloud/updatePassword` | PUT | 2 | 0 |  |  |
| [`cloud-version`](./cloud-version/) | `/cloud/version` | GET | 1 | 0 |  |  |
| [`cloud-wifinetworks`](./cloud-wifinetworks/) | `/cloud/wifiNetworks` | GET | 1 | 0 |  |  |
