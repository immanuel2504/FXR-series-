# `reportFilter` — situations

## Shape

```json
"reportFilter": {
  "duration": 5,
  "type": "PER_ANTENNA"
}
```

## Situation

Tag stays in the field. Without a report filter you get a flood of events.  
With `duration: 5`, that tag is reported again only after 5 seconds.

## RADIO_WIDE vs PER_ANTENNA

| type | Meaning |
|---|---|
| `PER_ANTENNA` | same tag can report again sooner on a **different** antenna |
| `RADIO_WIDE` | timeout is shared across the whole radio |

## duration 0

Use when you need every read, or metadata like `PHASE` / `CHANNEL`.

## INVENTORY reminder

Do not use `reportFilter` in INVENTORY.  
Use `modeSpecificSettings.interval` instead.

## One sentence

**`reportFilter` = how often to re-report the same tag (per antenna or radio-wide).**
