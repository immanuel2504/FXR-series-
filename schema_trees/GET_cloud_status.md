# GET /cloud/status — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Medium  
**Focus:** FXR 60/90 only: `ble`, `impinjGen2X`, `radioActivity` · FX9600 only: `imageDownloadProgress`, `overallUpdateProgress`, `radioActivitiy`, `status`, `updateProgressDetails`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
GET /cloud/status
│
├─ SHARED
│  ├─ antennas
│  ├─ cpu
│  ├─ flash
│  ├─ interfaceConnectionStatus
│  ├─ ntp
│  ├─ powerNegotiation
│  ├─ powerSource
│  ├─ radioConnection
│  ├─ ram
│  ├─ systemTime
│  ├─ temperature
│  └─ uptime
│
├─ FXR 60/90 only
│  ├─ ble
│  ├─ impinjGen2X
│  └─ radioActivity
│
└─ FX9600 only
   ├─ imageDownloadProgress
   ├─ overallUpdateProgress
   ├─ radioActivitiy
   ├─ status
   └─ updateProgressDetails
```

```mermaid
flowchart TB
  ROOT["GET /cloud/status"]
  SHARED["SHARED<br/>antennas<br/>cpu<br/>flash<br/>interfaceConnectionStatus<br/>ntp<br/>powerNegotiation<br/>powerSource<br/>radioConnection<br/>ram<br/>systemTime<br/>… +2"]
  FXR["FXR 60/90 only<br/>ble<br/>impinjGen2X<br/>radioActivity"]
  FX["FX9600 only<br/>imageDownloadProgress<br/>overallUpdateProgress<br/>radioActivitiy<br/>status<br/>updateProgressDetails"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `antennas` | yes | yes | shared |
| `ble` | yes | no | FXR 60/90 only |
| `cpu` | yes | yes | shared |
| `flash` | yes | yes | shared |
| `imageDownloadProgress` | no | yes | FX9600 only |
| `impinjGen2X` | yes | no | FXR 60/90 only |
| `interfaceConnectionStatus` | yes | yes | shared |
| `ntp` | yes | yes | shared |
| `overallUpdateProgress` | no | yes | FX9600 only |
| `powerNegotiation` | yes | yes | shared |
| `powerSource` | yes | yes | shared |
| `radioActivitiy` | no | yes | FX9600 only |
| `radioActivity` | yes | no | FXR 60/90 only |
| `radioConnection` | yes | yes | shared |
| `ram` | yes | yes | shared |
| `status` | no | yes | FX9600 only |
| `systemTime` | yes | yes | shared |
| `temperature` | yes | yes | shared |
| `updateProgressDetails` | no | yes | FX9600 only |
| `uptime` | yes | yes | shared |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `antennas`, `cpu`, `flash`, `interfaceConnectionStatus`, `ntp`, `powerNegotiation`, `powerSource`, `radioConnection`, `ram`, `systemTime`, `temperature`, `uptime` |
| **FXR 60/90 only** | `ble`, `impinjGen2X`, `radioActivity` |
| **FX9600 only** | `imageDownloadProgress`, `overallUpdateProgress`, `radioActivitiy`, `status`, `updateProgressDetails` |

---

## Verdict

**PARTIAL** — Divergence:

1. **FXR 60/90 only:** `ble`, `impinjGen2X`, `radioActivity`
2. **FX9600 only:** `imageDownloadProgress`, `overallUpdateProgress`, `radioActivitiy`, `status`, `updateProgressDetails`
