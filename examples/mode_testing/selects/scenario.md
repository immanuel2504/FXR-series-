# `selects` — situations

## Shape

```json
"selects": [
  {
    "target": "SL",
    "action": "ASSERTSL_NOTHING",
    "membank": "TID",
    "pointer": 6,
    "length": 24,
    "mask": "800600"
  }
],
"query": {
  "sel": "SL",
  "session": "S1",
  "tagPopulation": 10,
  "target": "A"
}
```

## Situation

You only want tags whose TID starts with a known chip family (`800600...`).

1. `selects` marks matching tags as SL  
2. `query.sel: SL` inventories only those tags  

Flip to `query.sel: NOT_SL` → you get the other tags.

## Field meaning (simple)

| Field | Meaning |
|---|---|
| `membank` | Where to look (EPC / TID / USER / RES) |
| `pointer` | Bit start position |
| `length` | How many bits to compare |
| `mask` | Hex pattern to match |
| `target` + `action` | What flag/state to set on match |

## vs `filter`

| | `selects` | `filter` |
|---|---|---|
| Where | Gen2 air Select | reader-side EPC filter |
| Needs query? | usually yes | prefix cannot use query |
| Can combine? | not with prefix filter | — |

## One sentence

**`selects` = Gen2 “mark these tags”, then `query` asks for marked or unmarked tags.**
