# GET /cloud/region — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Simple  
**Focus:** FXR 60/90 only: `FrequencyHopping`, `country`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
GET /cloud/region
│
├─ SHARED
│  ├─ channelData
│  ├─ lbtEnabled
│  ├─ maxTxPowerSupported
│  ├─ minTxPowerSupported
│  ├─ region
│  └─ regulatoryStandard
│
├─ FXR 60/90 only
│  ├─ FrequencyHopping
│  └─ country
│
└─ FX9600 only
   └─ (none)
```

```mermaid
flowchart TB
  ROOT["GET /cloud/region"]
  SHARED["SHARED<br/>channelData<br/>lbtEnabled<br/>maxTxPowerSupported<br/>minTxPowerSupported<br/>region<br/>regulatoryStandard"]
  FXR["FXR 60/90 only<br/>FrequencyHopping<br/>country"]
  FX["FX9600 only<br/>(none)"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `FrequencyHopping` | yes | no | FXR 60/90 only |
| `channelData` | yes | yes | shared |
| `country` | yes | no | FXR 60/90 only |
| `lbtEnabled` | yes | yes | shared |
| `maxTxPowerSupported` | yes | yes | shared |
| `minTxPowerSupported` | yes | yes | shared |
| `region` | yes | yes | shared |
| `regulatoryStandard` | yes | yes | shared |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `channelData`, `lbtEnabled`, `maxTxPowerSupported`, `minTxPowerSupported`, `region`, `regulatoryStandard` |
| **FXR 60/90 only** | `FrequencyHopping`, `country` |
| **FX9600 only** | *(none)* |

---

## Verdict

**PARTIAL** — Divergence:

1. **FXR 60/90 only:** `FrequencyHopping`, `country`
