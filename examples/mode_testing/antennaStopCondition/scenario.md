# `antennaStopCondition` — situations

## Shape

```json
"antennaStopCondition": {
  "type": "DURATION",
  "value": 100
}
```

Or per antenna:

```json
"antennas": [1, 2, 3],
"antennaStopCondition": [
  { "type": "DURATION", "value": 100 },
  { "type": "DURATION", "value": 200 },
  { "type": "DURATION", "value": 300 }
]
```

## Situation

Reader has antennas 1→2→3→4.  
`antennaStopCondition` answers: **when do I leave this antenna and go to the next?**

| type | Meaning (simple) |
|---|---|
| `DURATION` | Stay on this antenna for `value` (typical examples use ms-style numbers like 100/400) |
| `INVENTORY_COUNT` | Run this many inventory rounds on the antenna, then switch |
| `GPI` | Stay until GPI hits `port`/`signal` |
| `SINGLE_INVENTORY_LIMITED_DURATION` | One inventory round, limited by duration value |

## Not the same as

| Field | Scope |
|---|---|
| `antennaStopCondition` | per antenna switch |
| `radioStopConditions` | whole RF session end |
| PORTAL `stopInterval` | portal session end after last unique tag |

## One sentence

**`antennaStopCondition` = when to stop the current antenna and move on.**
