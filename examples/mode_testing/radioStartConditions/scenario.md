# `radioStartConditions` — situations

## Shape

```json
"radioStartConditions": {
  "type": "GPI",
  "gpis": [
    {
      "port": 1,
      "signal": "HIGH"
    }
  ]
}
```

## Situation

Operator presses Start in software (`/cloud/start`), but RF should wait until a beam-break sensor on GPI1 goes HIGH.

That is `radioStartConditions`.

## Types

| type | Simple meaning |
|---|---|
| `GPI` | wait for GPI, then start radio |
| `GPI_WITH_RESTART` | GPI can restart the inventory start behavior |

## vs PORTAL startTrigger

| Mode | Use |
|---|---|
| CUSTOM / SIMPLE / INVENTORY / CONVEYOR | `radioStartConditions` |
| PORTAL | `modeSpecificSettings.startTrigger` only |

## One sentence

**`radioStartConditions` = after start command, wait for GPI before RF begins.**
