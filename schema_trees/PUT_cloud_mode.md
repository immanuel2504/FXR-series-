# PUT /cloud/mode — schema trees

**Recheck status:** PARTIAL  
**Complexity:** Complex  
**Focus:** FXR 60/90 only: `component`, `inventoryProtocol`, `linkProfile`, `payload` · FX9600 only: `beams` · nested deltas: FXR=14 / FX9600=59 paths

**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`  
**Compare depth:** property paths up to 4 levels (schema only)

---

## Visual overview (where they diverge)

```text
PUT /cloud/mode
│
├─ SHARED (top-level)
│  ├─ accesses
│  ├─ antennaStopCondition
│  ├─ antennas
│  ├─ delayAfterSelects
│  ├─ delayBetweenAntennaCycles
│  ├─ environment
│  ├─ filter
│  ├─ modeSpecificSettings
│  ├─ query
│  ├─ radioStartConditions
│  ├─ radioStopConditions
│  ├─ reportFilter
│  ├─ rssiFilter
│  ├─ selects
│  ├─ tagMetaData
│  ├─ transmitPower
│  └─ type
│
├─ FXR 60/90 only (top-level)
│  ├─ component
│  ├─ inventoryProtocol
│  ├─ linkProfile
│  └─ payload
│
└─ FX9600 only (top-level)
   └─ beams
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/mode"]
  SHARED["SHARED top<br/>accesses<br/>antennaStopCondition<br/>antennas<br/>delayAfterSelects<br/>delayBetweenAntennaCycles<br/>environment<br/>filter<br/>modeSpecificSettings"]
  FXR["FXR 60/90 only top<br/>component<br/>inventoryProtocol<br/>linkProfile<br/>payload"]
  FX["FX9600 only top<br/>beams"]
  ROOT --> SHARED
  ROOT --> FXR
  ROOT --> FX
```

---

## Field comparison (top-level)

| Field | FXR 60/90 | FX9600 | Notes |
|---|---|---|---|
| `accesses` | yes | yes | shared (top-level) |
| `antennaStopCondition` | yes | yes | shared (top-level) |
| `antennas` | yes | yes | shared (top-level) |
| `beams` | no | yes | FX9600 only |
| `component` | yes | no | FXR 60/90 only |
| `delayAfterSelects` | yes | yes | shared (top-level) |
| `delayBetweenAntennaCycles` | yes | yes | shared (top-level) |
| `environment` | yes | yes | shared (top-level) |
| `filter` | yes | yes | shared (top-level) |
| `inventoryProtocol` | yes | no | FXR 60/90 only |
| `linkProfile` | yes | no | FXR 60/90 only |
| `modeSpecificSettings` | yes | yes | shared (top-level) |
| `payload` | yes | no | FXR 60/90 only |
| `query` | yes | yes | shared (top-level) |
| `radioStartConditions` | yes | yes | shared (top-level) |
| `radioStopConditions` | yes | yes | shared (top-level) |
| `reportFilter` | yes | yes | shared (top-level) |
| `rssiFilter` | yes | yes | shared (top-level) |
| `selects` | yes | yes | shared (top-level) |
| `tagMetaData` | yes | yes | shared (top-level) |
| `transmitPower` | yes | yes | shared (top-level) |
| `type` | yes | yes | shared (top-level) |

### Bucket summary (top-level)

| Bucket | Fields |
|---|---|
| **Shared** | `accesses`, `antennaStopCondition`, `antennas`, `delayAfterSelects`, `delayBetweenAntennaCycles`, `environment`, `filter`, `modeSpecificSettings`, `query`, `radioStartConditions`, `radioStopConditions`, `reportFilter`, `rssiFilter`, `selects`, `tagMetaData`, `transmitPower`, `type` |
| **FXR 60/90 only** | `component`, `inventoryProtocol`, `linkProfile`, `payload` |
| **FX9600 only** | `beams` |

---

## Nested path deltas (schema)

Compared **56** shared paths · **14** FXR 60/90-only · **59** FX9600-only (depth ≤ 4).

| Bucket | Count | Sample paths |
|---|---|---|
| Shared nested | 56 | `accesses`, `antennaStopCondition`, `antennaStopCondition.type`, `antennaStopCondition.value`, `antennaStopCondition.value.debounceTime`, `antennaStopCondition.value.port`, `antennaStopCondition.value.signal`, `antennas`, `delayAfterSelects`, `delayBetweenAntennaCycles`, `delayBetweenAntennaCycles.duration`, `delayBetweenAntennaCycles.type`, … +44 more |
| FXR 60/90 only nested | 14 | `component`, `inventoryProtocol`, `inventoryProtocol.mode`, `linkProfile`, `payload`, `tagMetaData.antennaNames`, `tagMetaData.gpsCoordinates`, `tagMetaData.gpsCoordinates.latitude`, `tagMetaData.gpsCoordinates.longitude`, `tagMetaData.readerLocation`, `tagMetaData.readerLocation.altitude`, `tagMetaData.readerLocation.latitude`, … +2 more |
| FX9600 only nested | 59 | `beams`, `beams.azimuth`, `beams.elevation`, `beams.polarization`, `modeSpecificSettings.aar`, `modeSpecificSettings.aar.address`, `modeSpecificSettings.aar.offset`, `modeSpecificSettings.aar.x`, `modeSpecificSettings.aar.y`, `modeSpecificSettings.aar.z`, `modeSpecificSettings.advancedConfig`, `modeSpecificSettings.advancedConfig.background_processing_interval_seconds`, … +47 more |

### Notes

- FXR 60/90 only: component, inventoryProtocol, linkProfile, payload (+ same tagMetaData extras as GET).
- FX9600 only: beams (+ same modeSpecificSettings.aar / advancedConfig extras as GET).
- type is present on both request schemas.

---

## Verdict

**PARTIAL** — FXR 60/90 only: `component`, `inventoryProtocol`, `linkProfile`, `payload` · FX9600 only: `beams` · nested deltas: FXR=14 / FX9600=59 paths
