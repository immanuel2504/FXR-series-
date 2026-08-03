# Learn `modeSpecificSettings` (PORTAL)

Schema: `portalsettings.v1` under `operatingMode.v1`

```text
modeSpecificSettings
└── [PORTAL]
    ├── startTrigger
    │   ├── port     (integer, default 1 if absent)
    │   └── signal   HIGH | LOW  (default LOW if absent)
    └── stopInterval (seconds; default 3 if absent)
```

## What it does

**PORTAL** mode = doorway / dock door style reads.

1. `startTrigger` — GPI signal starts reading  
2. `stopInterval` — stop reading N seconds after the last unique tag  

Do **not** use `radioStartConditions` / `radioStopConditions` in PORTAL — use these settings instead.

Flow: `PUT /cloud/mode` → `PUT /cloud/start` → trigger GPI → tags report → wait stopInterval → radio stops

## A. Core portal settings

| # | File | Learns |
|---|---|---|
| 0 | `00_portal_defaults.json` | no modeSpecificSettings (schema defaults) |
| 1 | `01_startTrigger_port1_HIGH.json` | typical GPI1 HIGH + stop 5s |
| 2 | `02_startTrigger_port1_LOW.json` | signal LOW |
| 3 | `03_startTrigger_port2_HIGH.json` | GPI port 2 |
| 4 | `04_startTrigger_only.json` | startTrigger only (stopInterval default ~3s) |
| 5 | `05_stopInterval_only.json` | stopInterval only (startTrigger defaults) |
| 6 | `06_stopInterval_3.json` | stop after 3s |
| 7 | `07_stopInterval_10.json` | stop after 10s |
| 8 | `08_stopInterval_30.json` | stop after 30s |

## B. Along with other fields

| # | File | Along with |
|---|---|---|
| 9 | `09_with_query.json` | `query` |
| 10 | `10_with_environment.json` | `environment` |
| 11 | `11_with_filter.json` | `filter` |
| 12 | `12_with_reportFilter.json` | `reportFilter` |
| 13 | `13_full_typical.json` | typical full PORTAL payload |

## C. Expect fail

| # | File | Why |
|---|---|---|
| 14 | `14_bad_portal_with_radioStartConditions.json` | radioStartConditions forbidden in PORTAL |
| 15 | `15_bad_portal_with_radioStopConditions.json` | radioStopConditions forbidden in PORTAL |
| 16 | `16_bad_portal_with_inventory_interval.json` | INVENTORY `interval` object wrong for PORTAL |

## Rules

1. `type` must be `PORTAL`  
2. Use `startTrigger` + `stopInterval` (not radio start/stop conditions)  
3. `signal` only `HIGH` or `LOW`  
4. `stopInterval` is seconds (integer)  
5. Do not put INVENTORY `interval` here
