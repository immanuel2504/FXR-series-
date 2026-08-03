# `rssiFilter` — situations

## Shape

```json
"rssiFilter": {
  "threshold": -72
}
```

## Situation

Far-away / weak tags clutter your events. You only want stronger reads near the antenna.

Set `threshold: -72` → ignore responses weaker than -72 dBm.

## Platform

**FX9600 only** per schema. On FXR90, treat as learn/docs — may not apply.

## One sentence

**`rssiFilter` = ignore tags weaker than this RSSI threshold (dBm).**
