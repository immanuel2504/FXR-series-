# Learn `rssiFilter`

Schema: `rssiFilter.v1` on `operatingMode.v1`

```text
rssiFilter
└── threshold  : integer dBm  (min -128, max -20)
```

## Platform note (important)

Schema says: **Currently ONLY supported by the FX9600.**

On **FXR90**, this field may be rejected or ignored. Still useful to learn the shape for docs/API completeness.

## What it does

Tags with RSSI **below** `threshold` are ignored by the radio (not inventoried).

| threshold | Effect (simple) |
|---|---|
| more negative (e.g. `-80`) | allow weaker tags (looser) |
| less negative (e.g. `-60`) | keep only stronger tags (stricter) |

If absent → no RSSI filter.

Always include `tagMetaData: ["RSSI"]` when testing so you can see values.

## A. Core

| # | File | threshold |
|---|---|---|
| 0 | `00_absent_no_rssi_filter.json` | none |
| 1 | `01_threshold_minus_72.json` | -72 (swagger-style) |
| 2 | `02_threshold_minus_60.json` | -60 (stricter) |
| 3 | `03_threshold_minus_80.json` | -80 (looser) |
| 4 | `04_threshold_min_minus_128.json` | -128 (schema min) |
| 5 | `05_threshold_max_minus_20.json` | -20 (schema max) |

## B. Combos

| # | File | Along with |
|---|---|---|
| 6 | `06_with_query.json` | query |
| 7 | `07_with_reportFilter.json` | reportFilter |
| 8 | `08_SIMPLE_mode.json` | SIMPLE |

## C. Expect fail (range)

| # | File | Why |
|---|---|---|
| 9 | `09_bad_threshold_above_max.json` | -10 > max -20 |
| 10 | `10_bad_threshold_below_min.json` | -140 < min -128 |

## Tip

1. Run `00` and note RSSI values  
2. Set threshold a bit above weak tags  
3. Confirm weak tags disappear
