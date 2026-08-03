# Learn `query`

Schema: `query.v1` on `operatingMode.v1`

```text
query
├── sel            : ALL | SL | NOT_SL
├── session        : S0 | S1 | S2 | S3
├── target         : A | B | AB
└── tagPopulation  : integer (>= 0)
```

Can be:
- **one object** → same query for all antennas  
- **array** → one query per antenna (length must match `antennas`)

## Defaults (if absent)

| Field | Default |
|---|---|
| `sel` | ALL |
| `session` | S1 |
| `target` | A |
| `tagPopulation` | 1 |

## What it does

Gen2 **Query** parameters: which tags reply (SL state), which session/target, and expected population size.

Often used with `selects` when `sel` is `SL` or `NOT_SL`.

Flow: `PUT /cloud/mode` → `PUT /cloud/start` → check tags → `PUT /cloud/stop`

## A. Field coverage

| # | File | Focus |
|---|---|---|
| 0 | `00_absent_default.json` | no query (defaults) |
| 1 | `01_sel_ALL_session_S1_target_A.json` | typical baseline |
| 2 | `02_sel_SL.json` | sel = SL |
| 3 | `03_sel_NOT_SL.json` | sel = NOT_SL |
| 4–6 | `04`–`06` session S0/S2/S3 | session enum |
| 7 | `07_target_B.json` | target B |
| 8 | `08_target_AB.json` | target AB |
| 9–10 | tagPopulation small/large | 10 vs 256 |

## B. Array + selects + filter

| # | File | Learns |
|---|---|---|
| 11 | `11_per_antenna_query_array.json` | per-antenna query |
| 12 | `12_with_selects_sel_SL.json` | selects mark SL, query asks SL |
| 13 | `13_with_selects_sel_NOT_SL.json` | same select, ask NOT_SL |
| 14 | `14_with_suffix_filter.json` | query + suffix filter OK |
| 15 | `15_with_regex_filter.json` | query + regex filter OK |

## C. Modes

| # | File | Mode |
|---|---|---|
| 16 | `16_SIMPLE_mode.json` | SIMPLE |
| 17 | `17_INVENTORY_mode.json` | INVENTORY |
| 18 | `18_PORTAL_mode.json` | PORTAL |

## D. Expect fail

| # | File | Why |
|---|---|---|
| 19 | `19_bad_with_prefix_filter.json` | query + prefix filter forbidden |
| 20 | `20_bad_array_length_mismatch.json` | query array length ≠ antennas |

## Rules

1. Cannot combine with `filter.match = prefix`  
2. Array form → length must match `antennas`  
3. `sel: SL` / `NOT_SL` usually needs matching `selects`  
4. Distinct from `filter` (EPC pattern) and `selects` (Gen2 Select command)
