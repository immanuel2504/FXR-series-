# Learn `reportFilter`

Schema: `tagReportFilter.v1` on `operatingMode.v1`

```text
reportFilter
├── duration   : integer seconds (>= 0)
├── type       : RADIO_WIDE | PER_ANTENNA
└── addl_keys  : optional [ "TID" ]
```

`duration` and `type` are required.

## What it does

Controls **how often the same tag is reported again**.

While a tag keeps being seen, the reader waits `duration` seconds before reporting it again (scope depends on `type`).

| type | Timeout scope |
|---|---|
| `PER_ANTENNA` | per antenna |
| `RADIO_WIDE` | whole radio |

| duration | Effect |
|---|---|
| `0` | report each read (needed for PHASE/CHANNEL metadata) |
| `> 0` | quieter reporting; SEEN_COUNT accumulates |

## Defaults if absent

| Mode | Default idea |
|---|---|
| SIMPLE | report tag once |
| PORTAL / CONVEYOR | first time per antenna |
| CUSTOM | mode-specific / product default |

## Constraints

1. **Not allowed in INVENTORY** → use `modeSpecificSettings.interval`  
2. **Cannot** combine with `accesses`  
3. `tagMetaData` with RESERVED/EPC/TID/USER needs `addl_keys`  
4. `addl_keys: ["TID"]` needs metadata `TID`, `PC`, `CRC` (+ `ANTENNA` if `PER_ANTENNA`)

## A. Core

| # | File | Focus |
|---|---|---|
| 0 | `00_absent_default.json` | no reportFilter |
| 1 | `01_PER_ANTENNA_duration_0.json` | every read, per antenna |
| 2 | `02_RADIO_WIDE_duration_0.json` | every read, radio-wide |
| 3 | `03_PER_ANTENNA_duration_1.json` | 1 second |
| 4 | `04_PER_ANTENNA_duration_5.json` | typical 5 seconds |
| 5 | `05_RADIO_WIDE_duration_5.json` | 5 seconds radio-wide |
| 6 | `06_PER_ANTENNA_duration_10.json` | quieter 10 seconds |
| 7 | `07_with_addl_keys_TID.json` | TID key + required metadata |
| 8 | `08_RADIO_WIDE_with_addl_keys_TID.json` | RADIO_WIDE + TID key |

## B. Modes / combos

| # | File | Along with |
|---|---|---|
| 9 | `09_SIMPLE_mode.json` | SIMPLE |
| 10 | `10_PORTAL_mode.json` | PORTAL |
| 11 | `11_CONVEYOR_mode.json` | CONVEYOR |
| 12 | `12_with_query.json` | query |
| 13 | `13_with_filter.json` | EPC filter |

## C. Expect fail

| # | File | Why |
|---|---|---|
| 14 | `14_bad_INVENTORY_mode.json` | reportFilter forbidden in INVENTORY |
| 15 | `15_bad_with_accesses.json` | reportFilter + accesses |
| 16 | `16_bad_TID_metadata_without_addl_keys.json` | TID meta without addl_keys |
| 17 | `17_bad_addl_keys_missing_required_metadata.json` | addl_keys TID without TID/PC/CRC |

## Tip

Compare `01` (noisy) vs `04` (every 5s). Watch `SEEN_COUNT` grow when duration > 0.
