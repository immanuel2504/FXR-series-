# `query` — situations

## Shape

```json
"query": {
  "sel": "ALL",
  "session": "S1",
  "tagPopulation": 100,
  "target": "A"
}
```

## Field meaning (simple)

| Field | Meaning |
|---|---|
| `sel` | Which tags may reply: all, only SL, or only not-SL |
| `session` | Gen2 inventory session S0–S3 |
| `target` | Inventory A, B, or alternate AB |
| `tagPopulation` | How many tags you expect (helps Q algorithm) |

## Situation

Many tags in the field. You want session S1, target A, and roughly 100 tags.

That is a normal `query`.

## With selects

1. `selects` marks matching tags as SL  
2. `query.sel: SL` asks only those tags  
3. Or `query.sel: NOT_SL` asks the others  

## Forbidden

`query` + `filter` with `match: prefix` → not allowed  
Use suffix/regex filter if you need both.

## One sentence

**`query` = Gen2 who-should-reply settings (sel / session / target / population).**
