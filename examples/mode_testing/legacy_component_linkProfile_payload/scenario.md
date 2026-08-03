# Legacy `component` / `linkProfile` / `payload`

## Shape (from swagger default FXR90 example)

```json
{
  "type": "CUSTOM",
  "component": "RC",
  "linkProfile": 3,
  "payload": "status"
}
```

## Meaning (simple)

| Field | Schema meaning |
|---|---|
| `component` | Legacy wrapper (compat) — example value `RC` |
| `linkProfile` | Link profile number (RF link settings id) |
| `payload` | Legacy wrapper (compat) — example values `status` / `mode` |

## Situation

Old clients still send these on `PUT /cloud/mode`. Reader accepts them for compatibility.

New configs usually do **not** need them:
- use `environment` for RF profile behavior
- use normal mode fields for everything else

## Not the same as pass-through

`PUT /cloud/pass-through` also has `component` + `payload`, but that is a different endpoint for raw RC commands.

## One sentence

**Legacy set_mode extras kept for old clients; new examples can omit them.**
