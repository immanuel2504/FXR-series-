# GET /cloud/network — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Complex  
**Focus:** FX9600 only: `dhcp`, `dnsAddress`, `gatewayAddress`, `ipAddress`, `macAddress`, `subnetMask` · nested deltas: FXR=77 / FX9600=9 paths

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`  
**Compare depth:** property paths up to 4 levels (schema only)

---

## Visual overview (where they diverge)

```text
GET /cloud/network
│
├─ SHARED (top-level)
│  ├─ hostName
│  └─ networkInterface
│
├─ FXR 60/90 only (top-level)
│  └─ (none)
│
└─ FX9600 only (top-level)
   ├─ dhcp
   ├─ dnsAddress
   ├─ gatewayAddress
   ├─ ipAddress
   ├─ macAddress
   └─ subnetMask
```

```mermaid
flowchart TB
  ROOT["GET /cloud/network"]
  SHARED["SHARED top<br/>hostName<br/>networkInterface"]
  FXR["FXR 60/90 only top<br/>(none)"]
  FX["FX9600 only top<br/>dhcp<br/>dnsAddress<br/>gatewayAddress<br/>ipAddress<br/>macAddress<br/>subnetMask"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison (top-level)

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `dhcp` | no | yes | FX9600 only |
| `dnsAddress` | no | yes | FX9600 only |
| `gatewayAddress` | no | yes | FX9600 only |
| `hostName` | yes | yes | shared (top-level) |
| `ipAddress` | no | yes | FX9600 only |
| `macAddress` | no | yes | FX9600 only |
| `networkInterface` | yes | yes | shared (top-level) |
| `subnetMask` | no | yes | FX9600 only |

### Bucket summary (top-level)

| Bucket | Fields |
|---|---|
| **Shared** | `hostName`, `networkInterface` |
| **FXR 60/90 only** | *(none)* |
| **FX9600 only** | `dhcp`, `dnsAddress`, `gatewayAddress`, `ipAddress`, `macAddress`, `subnetMask` |

---

## Nested path deltas (schema)

Compared **44** shared paths · **77** FXR 60/90-only · **9** FX9600-only (depth ≤ 4).

| Bucket | Count | Sample paths |
|---|---|---|
| Shared nested | 44 | `hostName`, `networkInterface`, `networkInterface.eth0`, `networkInterface.eth0.IPV4`, `networkInterface.eth0.IPV4.dhcp`, `networkInterface.eth0.IPV4.dnsAddress`, `networkInterface.eth0.IPV4.domainName`, `networkInterface.eth0.IPV4.gatewayAddress`, `networkInterface.eth0.IPV4.ipAddress`, `networkInterface.eth0.IPV4.subnetMask`, `networkInterface.eth0.IPV6`, `networkInterface.eth0.IPV6.dhcp`, … +32 more |
| FXR 60/90 only nested | 77 | `networkInterface.bnep0`, `networkInterface.bnep0.Status`, `networkInterface.bnep0.deviceDiscoverableName`, `networkInterface.bnep0.dhcpEndAddress`, `networkInterface.bnep0.dhcpStartAddress`, `networkInterface.bnep0.ipAddress`, `networkInterface.bnep0.isDiscoverable`, `networkInterface.bnep0.isEnabled`, `networkInterface.bnep0.isPairable`, `networkInterface.bnep0.macAddress`, `networkInterface.bnep0.passKey`, `networkInterface.bnep0.subnetMask`, … +65 more |
| FX9600 only nested | 9 | `dhcp`, `dnsAddress`, `gatewayAddress`, `ipAddress`, `macAddress`, `networkInterface.eth0.security.certificates`, `networkInterface.mlan0.accesspoint.ipaddress`, `networkInterface.mlan0.accesspoint.signalstrength`, `subnetMask` |

### Notes

- FX9600 schema is oneOf: (A) flat dhcp/ipAddress/macAddress/... OR (B) hostName + networkInterface.
- FXR 60/90 always uses hostName + networkInterface (no flat dhcp/ipAddress at root).
- FXR nested extras: bnep0, uap0, wan0 (+ richer eth0/mlan0 security).
- FX9600 nested extras: eth0.security.certificates, mlan0.accesspoint.ipaddress/signalstrength.

---

## Verdict

**PARTIAL** — FX9600 only: `dhcp`, `dnsAddress`, `gatewayAddress`, `ipAddress`, `macAddress`, `subnetMask` · nested deltas: FXR=77 / FX9600=9 paths
