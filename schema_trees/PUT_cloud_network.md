# PUT /cloud/network — schema trees

**Recheck status:** DIFF  
**Priority:** P0  
**Issue:** FXR: one root interface key (`eth0`/`mlan0`/…). FX9600: flat fields + `networkInterface` wrapper.

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
PUT /cloud/network
│
├─ SHARED / same idea
│  └─ eth0 / mlan0 IPV4 fields (dhcp, ipAddress, subnetMask, gatewayAddress, dnsAddress, domainName)
│
├─ FXR 60/90
│  ├─ root keys `eth0`, `mlan0`, `bnep0`, `uap0`, `wan0` (exactly one)
│  ├─ IPV6.prefix
│  └─ richer security / WAN / BT / hotspot
│
└─ FX9600
   ├─ flat `dhcp`, `ipAddress`, `subnetMask`, `gatewayAddress`, `dnsAddress`, `hostName`, `macAdress` (typo)
   └─ `networkInterface.eth0` / `networkInterface.mlan0` wrapper
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/network"]
  SHARED["SHARED / same idea<br/>eth0 / mlan0 IPV4 fields (dhcp, ipAddress, subnetMask, gatewayAddress, dnsAddress, domainName)"]
  FXR["FXR 60/90<br/>root keys `eth0`, `mlan0`, `bnep0`, `uap0`, `wan0` (exactly one)<br/>IPV6.prefix<br/>richer security / WAN / BT / hotspot"]
  FX["FX9600<br/>flat `dhcp`, `ipAddress`, `subnetMask`, `gatewayAddress`, `dnsAddress`, `hostName`, `macAdress` (typo)<br/>`networkInterface.eth0` / `networkInterface.mlan0` wrapper"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field / shape comparison

| Item | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `eth0 / mlan0 IPV4 fields (dhcp, ipAddress, subnetMask, gatewayAddress, dnsAddress, domainName)` | yes | yes | shared / same idea |
| `root keys `eth0`, `mlan0`, `bnep0`, `uap0`, `wan0` (exactly one)` | yes | no | FXR 60/90 |
| `IPV6.prefix` | yes | no | FXR 60/90 |
| `richer security / WAN / BT / hotspot` | yes | no | FXR 60/90 |
| `flat `dhcp`, `ipAddress`, `subnetMask`, `gatewayAddress`, `dnsAddress`, `hostName`, `macAdress` (typo)` | no | yes | FX9600 |
| ``networkInterface.eth0` / `networkInterface.mlan0` wrapper` | no | yes | FX9600 |

### Bucket summary

| Bucket | Items |
|---|---|
| **Shared / same idea** | `eth0 / mlan0 IPV4 fields (dhcp, ipAddress, subnetMask, gatewayAddress, dnsAddress, domainName)` |
| **FXR 60/90** | `root keys `eth0`, `mlan0`, `bnep0`, `uap0`, `wan0` (exactly one)`, `IPV6.prefix`, `richer security / WAN / BT / hotspot` |
| **FX9600** | `flat `dhcp`, `ipAddress`, `subnetMask`, `gatewayAddress`, `dnsAddress`, `hostName`, `macAdress` (typo)`, ``networkInterface.eth0` / `networkInterface.mlan0` wrapper` |

### Notes

- Largest DIFF — structural, not just extra fields.
- FX9600 schema mixes legacy flat + nested `networkInterface`.

---

## Normalize / adapter

Common: `{ hostName?, networkInterface: { eth0?, mlan0?, ... } }`. Adapter: FXR lift root iface → `networkInterface`; FX9600 prefer nested, map flat ↔ eth0.IPV4 when present.

---

## Verdict

**DIFF** — FXR: one root interface key (`eth0`/`mlan0`/…). FX9600: flat fields + `networkInterface` wrapper.


GET /cloud/network
└── response body
    │
    ├── FX9600
    │   └── oneOf
    │       ├── oneOf#0
    │       ├── oneOf#1
    │       │   ├── networkInterface.eth0
    │       │   │   └── security
    │       │   └── networkInterface.mlan0
    │       │       └── accesspoint
    │       │           └── security
    │       ├── oneOf#2
    │       │   └── networkInterface.eth0
    │       │       └── security
    │       └── oneOf#3
    │           └── networkInterface.mlan0
    │               └── accesspoint
    │
    └── FXR 60/90
        └── networkInterface
            ├── eth0
            ├── mlan0
            ├── bnep0          ← FXR only
            ├── wan0           ← FXR only
            │   ├── psim
            │   └── esim
            └── uap0            ← FXR only