# Learn `delayBetweenAntennaCycles`

Schema: `delayBetweenAntennaCycles.v1` on `operatingMode.v1`

```text
delayBetweenAntennaCycles
├── type      : DISABLED | NO_TAGS | NO_UNIQUE_TAGS
└── duration  : integer (milliseconds)
```

Both fields are required.

## What it does

Adds a **pause between antenna cycles** when the condition is met, so the reader can share spectrum when there is little to read.

| type | Wait when… |
|---|---|
| `DISABLED` | never wait (`duration` must be `0`) |
| `NO_TAGS` | no tags seen in the antenna cycle |
| `NO_UNIQUE_TAGS` | no new/unique tags seen in the antenna cycle |

If absent → FXR90/FX9600-style default is often ~75 ms on `NO_UNIQUE_TAGS` (see schema note).

Not the same as:
- `antennaStopCondition` (when to leave current antenna)
- `radioStopConditions` (when whole RF session ends)

## A. Core types

| # | File | Setting |
|---|---|---|
| 0 | `00_absent_default.json` | absent (schema default) |
| 1 | `01_DISABLED.json` | DISABLED + duration 0 |
| 2 | `02_NO_TAGS_75.json` | NO_TAGS 75 ms |
| 3 | `03_NO_UNIQUE_TAGS_75.json` | NO_UNIQUE_TAGS 75 ms |
| 4 | `04_NO_UNIQUE_TAGS_150.json` | longer wait |
| 5 | `05_NO_TAGS_200.json` | NO_TAGS 200 ms |

## B. Along with other fields / modes

| # | File | Along with |
|---|---|---|
| 6 | `06_with_antennaStopCondition.json` | antennaStopCondition |
| 7 | `07_with_query.json` | query |
| 8 | `08_CONVEYOR_mode.json` | CONVEYOR |
| 9 | `09_INVENTORY_mode.json` | INVENTORY + DISABLED |
| 10 | `10_SIMPLE_mode.json` | SIMPLE |

## C. Expect fail

| # | File | Why |
|---|---|---|
| 11 | `11_bad_DISABLED_nonzero_duration.json` | DISABLED requires duration 0 |
| 12 | `12_bad_NO_TAGS_zero_duration.json` | non-DISABLED requires non-zero duration |

## Rules

1. `DISABLED` → `duration` **must be 0**  
2. `NO_TAGS` / `NO_UNIQUE_TAGS` → `duration` **must be non-zero**  
3. `duration` unit = milliseconds
