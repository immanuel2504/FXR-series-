# Learn `filter` + fields you may use with it

Schema: `tagidfilter.v1` inside `operatingMode.v1`

Sample tags:

```text
A: E280111100001111
B: E280222200002222
C: 3000999900009999
D: E2801111FFFFAAAA
```

Flow: `PUT /cloud/mode` → `PUT /cloud/start` → check events → `PUT /cloud/stop`

## What can go with `filter`?

| Other field | With `prefix` | With `suffix` / `regex` |
|---|---|---|
| `environment`, `antennas`, `transmitPower` | yes | yes |
| `antennaStopCondition` | yes | yes |
| `inventoryProtocol` | yes | yes |
| `tagMetaData` | yes | yes |
| `reportFilter` | yes | yes |
| `radioStartConditions` / `radioStopConditions` | yes (not PORTAL) | yes |
| `delayBetweenAntennaCycles` | yes | yes |
| `accesses` | yes | yes |
| mode types SIMPLE / CUSTOM / INVENTORY / CONVEYOR | yes | yes |
| `query` | **no** | **yes** |
| `selects` / `delayAfterSelects` | **no** | **yes** |
| `rssiFilter` | FX9600 only — skip | skip |

---

## A. Core filter only (`00`–`12`)

| # | File | Focus |
|---|---|---|
| 0 | `00_no_filter.json` | baseline |
| 1–2 | prefix include / exclude | |
| 3–4 | short / long prefix hex | |
| 5–7 | suffix include / exclude / short | |
| 8–12 | regex variants (`12` uses `3008.*` — change to match your EPCs) | |

## B. Filter + query (`13`–`15`)

| # | File | Combo |
|---|---|---|
| 13 | `13_suffix_include_with_query.json` | suffix + query |
| 14 | `14_regex_include_with_query.json` | regex + query |
| 15 | `15_simple_mode_prefix_include.json` | SIMPLE + prefix |

## C. Expect fail (`16`–`19`)

| # | File | Why |
|---|---|---|
| 16 | `16_bad_prefix_with_query.json` | prefix + query |
| 17 | `17_bad_prefix_with_selects.json` | prefix + selects |
| 18 | `18_bad_prefix_odd_hex.json` | odd hex |
| 19 | `19_bad_prefix_non_hex.json` | non-hex |

## D. Filter + other fields users may use (`20`–`34`)

### Prefix-safe combos (no query / selects)

| # | File | Along with |
|---|---|---|
| 20 | `20_prefix_with_environment.json` | `environment` |
| 21 | `21_prefix_with_per_antenna_power.json` | per-antenna `transmitPower` |
| 22 | `22_prefix_with_antennaStopCondition.json` | `antennaStopCondition` |
| 23 | `23_prefix_with_reportFilter.json` | `reportFilter` |
| 24 | `24_prefix_with_tagMetaData.json` | richer `tagMetaData` |
| 25 | `25_prefix_with_radioStopConditions.json` | `radioStopConditions` |
| 26 | `26_prefix_with_radioStartConditions.json` | `radioStartConditions` (GPI) |
| 27 | `27_prefix_with_delayBetweenAntennaCycles.json` | `delayBetweenAntennaCycles` |
| 28 | `28_prefix_with_accesses.json` | `accesses` READ TID |
| 29 | `29_prefix_inventory_mode.json` | INVENTORY + interval |
| 30 | `30_prefix_conveyor_mode.json` | CONVEYOR |
| 35 | `35_prefix_portal_mode.json` | PORTAL + startTrigger (no radio start/stop) |

### Suffix / regex combos (query / selects allowed)

| # | File | Along with |
|---|---|---|
| 31 | `31_regex_with_selects_and_query.json` | regex + selects + query + delayAfterSelects |
| 32 | `32_regex_with_reportFilter_and_query.json` | regex + query + reportFilter |
| 33 | `33_suffix_with_selects_and_query.json` | suffix + selects + query |
| 34 | `34_regex_full_combo_like_swagger.json` | many fields together (swagger-style) |
