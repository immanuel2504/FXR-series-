# `delayBetweenAntennaCycles` — situations

## Shape

```json
"delayBetweenAntennaCycles": {
  "type": "NO_UNIQUE_TAGS",
  "duration": 75
}
```

## Situation

Four antennas keep cycling. When an antenna cycle finds **no new tags**, wait 75 ms before the next cycle so other readers can use the air.

That is `NO_UNIQUE_TAGS` + `duration: 75`.

## Types

| type | Simple meaning |
|---|---|
| `DISABLED` | never pause between cycles |
| `NO_TAGS` | pause if the cycle saw zero tags |
| `NO_UNIQUE_TAGS` | pause if the cycle saw no new unique tags |

## vs antennaStopCondition

| Field | Question it answers |
|---|---|
| `antennaStopCondition` | When do I leave **this** antenna? |
| `delayBetweenAntennaCycles` | After a cycle, should I **pause** before the next? |

## One sentence

**`delayBetweenAntennaCycles` = optional wait between antenna cycles when little/nothing new was read.**
