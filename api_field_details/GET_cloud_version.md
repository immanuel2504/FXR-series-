# GET /cloud/version — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Medium  
**Focus:** FX9600 only: `availableOsUpgrades`, `revertBackFirmware`

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## Visual overview (where they diverge)

```text
GET /cloud/version
│
├─ SHARED
│  ├─ cloudAgentApplication
│  ├─ model
│  ├─ radioControlApplication
│  ├─ radioFirmware
│  ├─ readerApplication
│  └─ serialNumber
│
├─ FXR 60/90 only
│  └─ (none)
│
└─ FX9600 only
   ├─ availableOsUpgrades
   └─ revertBackFirmware
```

```mermaid
flowchart TB
  ROOT["GET /cloud/version"]
  SHARED["SHARED<br/>cloudAgentApplication<br/>model<br/>radioControlApplication<br/>radioFirmware<br/>readerApplication<br/>serialNumber"]
  FXR["FXR 60/90 only<br/>(none)"]
  FX["FX9600 only<br/>availableOsUpgrades<br/>revertBackFirmware"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `availableOsUpgrades` | no | yes | FX9600 only |
| `cloudAgentApplication` | yes | yes | shared |
| `model` | yes | yes | shared |
| `radioControlApplication` | yes | yes | shared |
| `radioFirmware` | yes | yes | shared |
| `readerApplication` | yes | yes | shared |
| `revertBackFirmware` | no | yes | FX9600 only |
| `serialNumber` | yes | yes | shared |

### Bucket summary

| Bucket | Fields |
|---|---|
| **Shared** | `cloudAgentApplication`, `model`, `radioControlApplication`, `radioFirmware`, `readerApplication`, `serialNumber` |
| **FXR 60/90 only** | *(none)* |
| **FX9600 only** | `availableOsUpgrades`, `revertBackFirmware` |

---

## Verdict

**PARTIAL** — Divergence:

1. **FX9600 only:** `availableOsUpgrades`, `revertBackFirmware`
