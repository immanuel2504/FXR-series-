# Learn `radioStartConditions`

Schema: `radioStartConditions.v1` on `operatingMode.v1`

```text
radioStartConditions
├── type  : GPI | GPI_WITH_RESTART
└── gpis[]
    ├── port          (1–2)
    ├── signal        HIGH | LOW
    └── debounceTime  optional ms
```

## What it does

After `PUT /cloud/start`, controls **when the radio actually begins** inventorying tags.

| Setting | Behavior |
|---|---|
| absent | start immediately on `/cloud/start` |
| `GPI` | wait for GPI trigger, then start |
| `GPI_WITH_RESTART` | GPI can restart inventory behavior |

Not the same as:
- PORTAL `startTrigger` (use that in PORTAL instead)
- `antennaStopCondition` GPI (per-antenna stop)

**Forbidden in PORTAL mode.**

## Test flow

1. `PUT /cloud/mode` with one of these JSON files  
2. `PUT /cloud/start` → radio waits (for GPI examples)  
3. Drive GPI to the configured signal  
4. Tags should start reporting  
5. `PUT /cloud/stop`

## A. Core

| # | File | Focus |
|---|---|---|
| 0 | `00_absent_immediate_start.json` | starts right away |
| 1 | `01_GPI_port1_HIGH.json` | typical GPI1 HIGH |
| 2 | `02_GPI_port1_LOW.json` | signal LOW |
| 3 | `03_GPI_port2_HIGH.json` | GPI port 2 |
| 4 | `04_GPI_WITH_RESTART.json` | GPI_WITH_RESTART |
| 5 | `05_GPI_with_debounce.json` | debounceTime |
| 6 | `06_multiple_gpis.json` | more than one GPI |

## B. Combos / modes

| # | File | Along with |
|---|---|---|
| 7 | `07_with_radioStopConditions.json` | radioStop duration |
| 8 | `08_with_query.json` | query |
| 9 | `09_SIMPLE_mode.json` | SIMPLE |
| 10 | `10_INVENTORY_mode.json` | INVENTORY |
| 11 | `11_CONVEYOR_mode.json` | CONVEYOR |

## C. Expect fail

| # | File | Why |
|---|---|---|
| 12 | `12_bad_PORTAL_mode.json` | radioStartConditions forbidden in PORTAL |
| 13 | `13_bad_GPI_missing_port.json` | gpi.port required |

## Rules

1. Not allowed in `PORTAL` — use `modeSpecificSettings.startTrigger`  
2. Each GPI needs `port` + `signal`  
3. Needs a real GPI event after `/cloud/start` or you will see no tags
