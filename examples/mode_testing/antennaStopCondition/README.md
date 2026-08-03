# Learn `antennaStopCondition`

Schema: `antennaStopCondition.v1` on `operatingMode.v1`

```text
antennaStopCondition
├── type   : DURATION | INVENTORY_COUNT | GPI | SINGLE_INVENTORY_LIMITED_DURATION
└── value  : number  OR  gpi object (when type = GPI)
```

Can be:
- **one object** → same stop rule for all antennas  
- **array** → one stop rule per antenna (length must match `antennas`)

## What it does

Controls **how long / until when each antenna stays active** before the reader moves to the next antenna.

This is **not** the whole radio session stop (`radioStopConditions`).  
This is **per-antenna** dwell / switch condition.

If absent → single inventory round, max about `1/N` seconds (N = enabled antennas).

Flow: `PUT /cloud/mode` → `PUT /cloud/start` → watch antenna switching → `PUT /cloud/stop`

## A. Types

| # | File | type | value |
|---|---|---|---|
| 0 | `00_absent_default.json` | absent | schema default |
| 1 | `01_DURATION_100.json` | DURATION | 100 |
| 2 | `02_DURATION_400.json` | DURATION | 400 |
| 3 | `03_INVENTORY_COUNT_1.json` | INVENTORY_COUNT | 1 |
| 4 | `04_INVENTORY_COUNT_5.json` | INVENTORY_COUNT | 5 |
| 5 | `05_GPI_port1_HIGH.json` | GPI | port 1 HIGH |
| 6 | `06_GPI_port1_LOW.json` | GPI | port 1 LOW |
| 7 | `07_GPI_with_debounce.json` | GPI | + debounceTime |
| 8 | `08_SINGLE_INVENTORY_LIMITED_DURATION.json` | SINGLE_INVENTORY_LIMITED_DURATION | 100 |

## B. Per-antenna array

| # | File | Learns |
|---|---|---|
| 9 | `09_per_antenna_DURATION_array.json` | different DURATION per antenna |
| 10 | `10_per_antenna_mixed_types.json` | mixed types per antenna |

## C. Modes + other fields

| # | File | Along with |
|---|---|---|
| 11 | `11_DURATION_SIMPLE_mode.json` | SIMPLE |
| 12 | `12_DURATION_CONVEYOR_mode.json` | CONVEYOR |
| 13 | `13_DURATION_INVENTORY_mode.json` | INVENTORY + interval |
| 14 | `14_with_query.json` | query |
| 15 | `15_with_filter.json` | filter |
| 16 | `16_with_delayBetweenAntennaCycles.json` | delayBetweenAntennaCycles |

## D. Expect fail

| # | File | Why |
|---|---|---|
| 17 | `17_bad_array_length_mismatch.json` | array length ≠ antennas length |
| 18 | `18_bad_GPI_missing_port.json` | GPI value missing required `port` |

## Rules

1. Array form → length must match `antennas`  
2. `type: GPI` → `value` is `{ port, signal [, debounceTime] }`  
3. Other types → `value` is a number  
4. Distinct from `radioStopConditions` (whole session) and PORTAL `stopInterval`
