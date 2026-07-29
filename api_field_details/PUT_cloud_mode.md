# PUT /cloud/mode — simple notes

**Recheck status:** PARTIAL  
**Side:** REQUEST  
**#:** 24

## Summary table

| | Content |
|---|---|
| **Shared / Common** | `type`, `modeSpecificSettings` (interval, startTrigger/stopInterval), `environment`, `antennas`, `filter`, `transmitPower`, `antennaStopCondition`, `query`, `selects`, `delayAfterSelects`, `accesses`, `delayBetweenAntennaCycles`, `tagMetaData`, `radioStartConditions`, `radioStopConditions`, `reportFilter`, `rssiFilter` |
| **FXR 60/90 only** | `inventoryProtocol`, `component`, `linkProfile`, `payload` |
| **FX9600 only / Differences** | `type=DIRECTIONALITY` only on FX9600; `modeSpecificSettings` adds `basicConfig`, `advancedConfig`, `aar`; `basicConfig` adds `beamConfig` and `zoneNames[]`; `beamConfig.beams[]` and root `body.beams[]` absent on FXR; `LOCK.actions[]` has additional enum values; `tagMetaData` structure differs; `READ.config` uses `wordCount` vs FXR `wordCounter` |
| **Status** | **PARTIAL** |

## Diff tree

```text
                    PUT /cloud/mode
                          |
             +------------+------------+
             |                         |
         FXR 60/90                  FX9600
             |                         |
             |                         +-- DIRECTIONALITY
             |                         |    +-- basicConfig
             |                         |    |    +-- beamConfig
             |                         |    |    +-- zoneNames[]
             |                         |    +-- advancedConfig
             |                         |    +-- aar
             |                         |
             +-- inventoryProtocol     |
             +-- component             |
             +-- linkProfile           |
             +-- payload               |
                                       +-- beams[]
```

Also: `wordCounter` (FXR) vs `wordCount` (FX9600); `tagMetaData` shape differs; FX9600 `LOCK.actions[]` extra enums.

## Full trees
- [FXR full tree](PUT_cloud_mode_FXR_tree.md)
- [FX9600 full tree](PUT_cloud_mode_FX9600_tree.md)




PUT /cloud/mode
└── request body
    │
    ├── COMMON
    │   ├── type
    │   ├── modeSpecificSettings
    │   │   ├── oneOf#0 → interval
    │   │   └── oneOf#1 → startTrigger + stopInterval
    │   ├── environment
    │   ├── antennas
    │   ├── filter
    │   ├── transmitPower
    │   ├── antennaStopCondition
    │   ├── query
    │   ├── selects
    │   ├── delayAfterSelects
    │   ├── accesses
    │   ├── delayBetweenAntennaCycles
    │   ├── tagMetaData
    │   ├── radioStartConditions
    │   ├── radioStopConditions
    │   ├── reportFilter
    │   └── rssiFilter
    │
    ├── FXR 60/90 ONLY
    │   ├── inventoryProtocol
    │   ├── component
    │   ├── linkProfile
    │   └── payload
    │
    └── FX9600 ONLY
        ├── type → DIRECTIONALITY
        │
        ├── modeSpecificSettings.oneOf#2
        │   ├── basicConfig
        │   │   ├── readerHeight
        │   │   ├── tagHeight
        │   │   ├── orientation
        │   │   ├── zonePlan
        │   │   ├── innerZoneWidth
        │   │   ├── zoneExtension
        │   │   ├── beamConfig
        │   │   │   ├── density
        │   │   │   └── beams[]
        │   │   └── zoneNames[]
        │   │
        │   ├── advancedConfig
        │   │   └── direction/location/speed/
        │   │       regression/reporting settings
        │   │
        │   └── aar
        │       ├── address
        │       ├── x
        │       ├── y
        │       ├── z
        │       └── offset
        │
        └── beams[]
            ├── azimuth
            ├── elevation
            └── polarization