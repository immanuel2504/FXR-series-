# `filter` — schema-based situations

From `tagidfilter.v1` in `FXR90-rest-api.yaml`.

## What filter is

```json
"filter": {
  "value": "...",
  "match": "prefix | suffix | regex",
  "operation": "include | exclude"
}
```

All three fields are required.

---

## Core matrix

| Situation | match | operation | Meaning |
|---|---|---|---|
| Keep company tags | prefix | include | EPC starts with value |
| Drop company tags | prefix | exclude | EPC starts with value → drop |
| Keep batch ending | suffix | include | EPC ends with value |
| Drop batch ending | suffix | exclude | EPC ends with value → drop |
| Keep by pattern | regex | include | EPC matches regex |
| Drop by pattern | regex | exclude | EPC matches regex → drop |

---

## Value rules

| Rule | Example |
|---|---|
| prefix/suffix need even hex | `E2`, `E280`, `E2801111`, `AA` |
| longer prefix = tighter | `E2801111` keeps A,D only |
| regex can start/end/contain | `^E280.*`, `.*1111$`, `.*1111.*` |
| swagger example style | `3008.*` |

---

## Allowed combo

- `suffix` + `query` → OK (`13_...`)
- `regex` + `query` → OK (`14_...`)
- filter in `SIMPLE` mode → OK (`15_...`)

---

## Forbidden / invalid

| File | Constraint |
|---|---|
| `16_bad_prefix_with_query.json` | prefix cannot with query |
| `17_bad_prefix_with_selects.json` | prefix cannot with selects |
| `18_bad_prefix_odd_hex.json` | odd hex length |
| `19_bad_prefix_non_hex.json` | non-hex characters |

Expect errors (often 422) on these.

---

## Filter + other fields (users may use together)

Prefix can combine with almost everything **except** `query` and `selects`.

Examples: `20`–`30` (`environment`, power, stop conditions, reportFilter, metadata, GPI start, accesses, INVENTORY, CONVEYOR).

Suffix / regex can also add `query` and `selects`: `13`–`14`, `31`–`34`.

---

## One sentence

**`filter` picks which EPCs; other mode fields still configure RF, reporting, and Gen2 behavior around it.**
