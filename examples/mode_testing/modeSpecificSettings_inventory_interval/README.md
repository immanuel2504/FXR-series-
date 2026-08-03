# Learn `modeSpecificSettings.interval` (INVENTORY)

Schema: `inventorysettings.v1` under `operatingMode.v1`

```text
modeSpecificSettings
└── [INVENTORY] interval
    ├── unit   : seconds | minutes | hours | days
    └── value  : integer
```

## What it does

In **INVENTORY** mode, `interval` controls **how often each tag is reported**.

If `interval` is absent → default is about **once per minute** per tag per antenna.

Do **not** use `reportFilter` in INVENTORY — use `interval` instead.

Flow: `PUT /cloud/mode` → `PUT /cloud/start` → watch report rate → `PUT /cloud/stop`

## A. Unit coverage

| # | File | interval | Expect |
|---|---|---|---|
| 0 | `00_inventory_default_no_interval.json` | absent | ~1 report/min (default) |
| 1 | `01_interval_seconds_5.json` | 5 seconds | frequent reports |
| 2 | `02_interval_seconds_60.json` | 60 seconds | ~1/min |
| 3 | `03_interval_minutes_1.json` | 1 minute | ~1/min |
| 4 | `04_interval_minutes_5.json` | 5 minutes | slow |
| 5 | `05_interval_hours_1.json` | 1 hour | very slow |
| 6 | `06_interval_days_1.json` | 1 day | extremely slow |

## B. Along with other fields

| # | File | Along with |
|---|---|---|
| 7 | `07_interval_with_query.json` | `query` |
| 8 | `08_interval_with_environment.json` | `environment` |
| 9 | `09_interval_with_filter.json` | `filter` (prefix) |
| 10 | `10_interval_with_antennaStopCondition.json` | `antennaStopCondition` |
| 11 | `11_interval_full_typical.json` | typical full INVENTORY payload |

## C. Expect fail

| # | File | Why |
|---|---|---|
| 12 | `12_bad_inventory_with_reportFilter.json` | `reportFilter` forbidden in INVENTORY |
| 13 | `13_bad_inventory_with_accesses.json` | `accesses` forbidden in INVENTORY |

## Rules

1. `type` must be `INVENTORY` for this `interval` object  
2. Use `interval`, not `reportFilter`, to control report rate  
3. `accesses` cannot be set in INVENTORY  
4. `unit` enum only: `seconds`, `minutes`, `hours`, `days`
