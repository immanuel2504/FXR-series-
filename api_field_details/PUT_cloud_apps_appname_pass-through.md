# PUT /cloud/apps/{appname}/pass-through — clear issue notes

**Recheck status:** PARTIAL  
**Side:** REQUEST only  
**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## What is the issue? (read this first)

**Both devices send `userapp` and `command` in the body — but `command` is not the same shape.**

| | FXR 60/90 | FX9600 |
|---|---|---|
| Path | `/cloud/apps/{appname}/pass-through` | same |
| Body `userapp` | string (required) | string (required) |
| Body `command` | **object** with `message` | **string** |

This is **not**:
- “FX9600 is missing `command.message`”
- “FXR is missing `command`”

This **is**:
- Same field name `command`, **incompatible types** (object vs string)

---

## Examples that show the problem

### FXR 60/90 (today)

```http
PUT /cloud/apps/mylogger/pass-through
Content-Type: application/json

{
  "userapp": "mylogger",
  "command": {
    "message": "Hello World!!!"
  }
}
```

### FX9600 (today)

```http
PUT /cloud/apps/sample/pass-through
Content-Type: application/json

{
  "userapp": "sample",
  "command": "Hello World!!!"
}
```

A client written for one device **cannot** reuse the same `command` payload on the other without changing code.

---

## How this maps to the Excel row

| Excel column | Meaning |
|---|---|
| Shared: `userapp` | Both require body `userapp` |
| Only FXR: `command.message` | FXR’s `command` is an **object**; the string lives at `command.message` |
| Only FX9600: `command` | FX9600’s `command` is a **string** at the top level |
| Status: PARTIAL | Shared `userapp`, but `command` shape differs |

---

## What needs to be decided (common REST)

1. **Pick one `command` type for both devices**
   - Option A: string — `{ "command": "Hello" }`
   - Option B: object — `{ "command": { "message": "Hello" } }`
2. Optionally decide whether body `userapp` stays (path already has `{appname}`).

---

## Verdict

**PARTIAL** — Issue is the **`command` type mismatch** (FXR object/`message` vs FX9600 string), not a missing field name.
