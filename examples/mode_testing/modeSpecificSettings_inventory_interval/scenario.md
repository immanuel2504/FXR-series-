# INVENTORY `interval` — situations

## Shape

```json
"type": "INVENTORY",
"modeSpecificSettings": {
  "interval": {
    "unit": "seconds",
    "value": 60
  }
}
```

## Situation

Warehouse stock count: tags stay in the field a long time. You do **not** want a flood of events. You want each tag reported every N seconds/minutes.

That is what `interval` does.

| unit | meaning |
|---|---|
| `seconds` | report every N seconds |
| `minutes` | report every N minutes |
| `hours` | report every N hours |
| `days` | report every N days |

## Default

No `modeSpecificSettings` → schema default ≈ once per minute.

## Important

- INVENTORY → use `interval`  
- Not INVENTORY → do **not** use this interval object (PORTAL uses different settings)  
- Never pair INVENTORY with `reportFilter` or `accesses`

## One sentence

**`interval` = how often the same tag is reported again in INVENTORY mode.**
