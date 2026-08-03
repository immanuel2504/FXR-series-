# Learn `accesses`

Schema: `access_cmds.v1` on `operatingMode.v1`

```text
accesses[]
├── type: READ | WRITE | ACCESS | LOCK | KILL
└── config: (depends on type)
```

## Command types

| type | config |
|---|---|
| `READ` | `membank`, `wordPointer`, `wordCounter` |
| `WRITE` | `membank`, `wordPointer`, `data` [, `blockSize`] |
| `ACCESS` | `password` (8 hex chars) |
| `LOCK` | `actions[]` (bank lock enums) |
| `KILL` | `password` (8 hex chars) |

`membank` for READ/WRITE: `EPC` | `TID` | `USER` | `RESERVED`

## Important constraints

1. **Not allowed in INVENTORY mode**  
2. **Cannot** combine with `reportFilter`  
3. **Cannot** use `tagMetaData` with `RESERVED` / `EPC` / `TID` / `USER` (use ANTENNA/RSSI only)  
4. Can be one list for all antennas, or array-of-arrays per antenna  

## Safety

| Safe to try | Careful | Do not run casually |
|---|---|---|
| `01`–`05`, `09`–`13` READ/ACCESS | `06`–`08` WRITE/LOCK | `17` KILL — permanent |

Use spare tags for WRITE/LOCK/KILL. Update passwords if tags are not `00000000`.

## A. Core

| # | File | Focus |
|---|---|---|
| 0 | `00_absent_no_accesses.json` | baseline |
| 1 | `01_READ_TID.json` | READ TID |
| 2 | `02_READ_EPC.json` | READ EPC |
| 3 | `03_READ_USER.json` | READ USER |
| 4 | `04_READ_RESERVED.json` | READ RESERVED |
| 5 | `05_ACCESS_password.json` | ACCESS then READ |
| 6 | `06_WRITE_USER.json` | WRITE USER |
| 7 | `07_WRITE_with_blockSize.json` | BlockWrite |
| 8 | `08_LOCK_EPC_bank.json` | LOCK |
| 9 | `09_multiple_READ.json` | multiple access cmds |
| 10 | `10_per_antenna_accesses.json` | per-antenna arrays |

## B. Combos / modes

| # | File | Along with |
|---|---|---|
| 11 | `11_with_filter.json` | prefix filter |
| 12 | `12_with_selects.json` | selects + query |
| 13 | `13_SIMPLE_mode.json` | SIMPLE |

## C. Expect fail / danger

| # | File | Why |
|---|---|---|
| 14 | `14_bad_INVENTORY_mode.json` | accesses forbidden in INVENTORY |
| 15 | `15_bad_with_reportFilter.json` | accesses + reportFilter |
| 16 | `16_bad_with_tagMetaData_TID.json` | accesses + TID metadata |
| 17 | `17_KILL_DO_NOT_RUN.json` | schema shape only — destroys tag |

## Tip

Start with `01_READ_TID.json`. Access data usually appears in access/tag events (not via forbidden TID metadata).
