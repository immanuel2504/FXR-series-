# Learn `selects`

Schema: array of `select.v1` on `operatingMode.v1`

```text
selects[]
├── target    : SL | S0 | S1 | S2 | S3
├── action    : ASSERTSL_* | DEASSERTSL_* | INVA_* | INVB_* | ...
├── membank   : EPC | TID | USER | RES
├── pointer   : integer (bit pointer)
├── length    : integer (bits)
├── mask      : even-length hex string
└── truncate  : optional integer (default 0)
```

Also related: `delayAfterSelects` (0–65 ms) — wait after last select before query.

## What it does

Gen2 **Select** command: mark tags (usually set SL or session state) based on a memory mask.  
Then `query.sel` asks `SL` / `NOT_SL` / `ALL`.

Forms:
1. `[ select, select, ... ]` → same selects on all antennas  
2. `[ [selects for ant1], [selects for ant2], ... ]` → per antenna (length = antennas)

If absent → no Select is issued.

## A. Core patterns

| # | File | Learns |
|---|---|---|
| 0 | `00_absent_no_selects.json` | baseline, no Select |
| 1 | `01_TID_mask_assert_SL.json` | TID mask → SL, query SL |
| 2 | `02_TID_mask_ask_NOT_SL.json` | same select, query NOT_SL |
| 3 | `03_EPC_mask_assert_SL.json` | EPC bank mask |
| 4 | `04_session_S1_INVB_NOTHING.json` | session-target select |
| 5 | `05_membank_USER.json` | USER bank |
| 6 | `06_with_truncate.json` | truncate field |
| 7 | `07_multiple_selects.json` | several selects applied |
| 8 | `08_with_delayAfterSelects.json` | delayAfterSelects = 5 |
| 9 | `09_per_antenna_selects.json` | array-of-arrays |
| 10 | `10_action_DEASSERTSL_NOTHING.json` | different action |

## B. Along with other fields / modes

| # | File | Along with |
|---|---|---|
| 11 | `11_with_regex_filter.json` | regex filter OK |
| 12 | `12_SIMPLE_mode.json` | SIMPLE |
| 13 | `13_tag_focus_style.json` | swagger-style Tag Focus pattern |

## C. Expect fail

| # | File | Why |
|---|---|---|
| 14 | `14_bad_with_prefix_filter.json` | selects + prefix filter forbidden |
| 15 | `15_bad_mask_odd_hex.json` | mask odd hex length |
| 16 | `16_bad_per_antenna_length_mismatch.json` | outer array ≠ antennas length |

## Rules

1. Required: `target`, `action`, `membank`, `pointer`, `length`, `mask`  
2. `mask` = even hex digits; `length` is bits (often `mask hex chars * 4`)  
3. Cannot use with `filter.match = prefix`  
4. Pair with `query.sel` (`SL` / `NOT_SL` / `ALL`)  
5. Update `mask` from a real TID/EPC on your tags before testing

## Tip

1. Read tags with no selects (`00`) and note TID/EPC  
2. Put that pattern into `mask`  
3. Try `01` then `02` to see SL vs NOT_SL flip
