# Learn `radioStopConditions`

Schema: `radioStopConditions.v1` on `operatingMode.v1`

```text
radioStopConditions
├── duration                         seconds to run
├── antennaCycles                    full antenna cycles then stop
├── tagCount                         stop after N tags
├── durationAfterNoMoreUniqueTags    seconds after last unique tag
└── gpis[]                           stop on GPI (port/signal/debounce)
```

All fields optional. If the whole object is absent → run until `PUT /cloud/stop`.

## What it does

Controls when the **whole RF session** ends (after `/cloud/start`).

Not the same as:
- `antennaStopCondition` (leave current antenna / switch)
- PORTAL `stopInterval` (use that in PORTAL instead)

**Forbidden in PORTAL mode.**

## Mutual exclusion

`tagCount` **cannot** be set with `durationAfterNoMoreUniqueTags`.

## A. Core stop reasons

| # | File | Stop when |
|---|---|---|
| 0 | `00_absent_run_until_stop.json` | only manual `/cloud/stop` |
| 1 | `01_duration_30.json` | 30 seconds |
| 2 | `02_duration_60.json` | 60 seconds |
| 3 | `03_antennaCycles_10.json` | 10 antenna cycles |
| 4 | `04_tagCount_50.json` | 50 tags |
| 5 | `05_durationAfterNoMoreUniqueTags_5.json` | 5s after last unique tag |
| 6 | `06_gpis_port1_HIGH.json` | GPI1 HIGH |
| 7 | `07_gpis_with_debounce.json` | GPI + debounce |
| 8 | `08_duration_and_antennaCycles.json` | duration + antennaCycles |

## B. Combos / modes

| # | File | Along with |
|---|---|---|
| 9 | `09_with_radioStartConditions.json` | GPI start + duration stop |
| 10 | `10_SIMPLE_mode.json` | SIMPLE |
| 11 | `11_INVENTORY_mode.json` | INVENTORY |
| 12 | `12_CONVEYOR_mode.json` | CONVEYOR |
| 13 | `13_with_query.json` | query + tagCount |

## C. Expect fail

| # | File | Why |
|---|---|---|
| 14 | `14_bad_PORTAL_mode.json` | radioStopConditions forbidden in PORTAL |
| 15 | `15_bad_tagCount_and_durationAfterNoMoreUniqueTags.json` | mutually exclusive fields |

## Test tip

Use `01_duration_30.json`: start → watch ~30s → radio should stop without calling `/cloud/stop`.
