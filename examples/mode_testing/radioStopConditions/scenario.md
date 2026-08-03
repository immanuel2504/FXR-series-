# `radioStopConditions` — situations

## Shape

```json
"radioStopConditions": {
  "duration": 60
}
```

## Situation

You start inventory, want it to run for one minute, then RF should stop by itself.

That is `duration: 60`.

## Stop reasons

| Field | Stop when |
|---|---|
| `duration` | N seconds elapsed |
| `antennaCycles` | N full passes through antennas |
| `tagCount` | N tags inventoried |
| `durationAfterNoMoreUniqueTags` | N seconds with no new unique tags |
| `gpis` | GPI hits configured signal |

## vs other “stop” fields

| Field | Scope |
|---|---|
| `radioStopConditions` | whole RF session |
| `antennaStopCondition` | current antenna only |
| PORTAL `stopInterval` | portal session end |

## One sentence

**`radioStopConditions` = when the whole radio operation should end after start.**
