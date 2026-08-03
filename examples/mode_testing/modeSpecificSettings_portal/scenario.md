# PORTAL `modeSpecificSettings` — situations

## Shape

```json
"type": "PORTAL",
"modeSpecificSettings": {
  "startTrigger": {
    "port": 1,
    "signal": "HIGH"
  },
  "stopInterval": 5
}
```

## Situation

Dock door portal: a sensor (GPI) goes HIGH when a pallet enters. Reader starts. After the last new tag is seen, wait 5 seconds, then stop.

| Field | Meaning |
|---|---|
| `startTrigger.port` | Which GPI pin starts reads |
| `startTrigger.signal` | `HIGH` or `LOW` edge/level to start |
| `stopInterval` | Seconds after last unique tag before stop |

## Defaults (if omitted)

| Field | Default |
|---|---|
| `startTrigger.port` | 1 |
| `startTrigger.signal` | LOW |
| `stopInterval` | 3 seconds |

## Forbidden in PORTAL

- `radioStartConditions` → use `startTrigger`  
- `radioStopConditions` → use `stopInterval`  
- INVENTORY `interval` object → wrong mode settings

## One sentence

**PORTAL settings = GPI starts reading, `stopInterval` ends reading after tags are gone.**
