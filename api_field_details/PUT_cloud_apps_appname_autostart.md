# PUT /cloud/apps/{appname}/autostart — clear issue notes

**Recheck status:** DIFF (almost same pattern as start/stop/uninstall)  
**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`  
**Scope:** REST only (MQTT covered in separate MQTT docs)

---

## What is the issue? (read this first)

**Both devices pass the app name as a path parameter** and both use body field `autostart`.

```text
PUT /cloud/apps/{appname}/autostart
```

| | FXR 60/90 | FX9600 |
|---|---|---|
| App name in path `{appname}` | **Yes** | **Yes** |
| Body field `autostart` | **Yes** | **Yes** |
| Body field `appname` | Yes (remove) | No |
| Change needed? | **Yes — FXR 60/90** | **No — FX9600** |

**Only FXR 60/90 change required:**
1. Remove `appname` from the REST request body schema.
2. Update examples so they **do not include `appname`** (app name stays in the path only).

**FX9600:** already correct (`autostart` only) — **no changes required**.

---

## Examples

### Wrong (FXR today — do not use for common REST)

```http
PUT /cloud/apps/mylogger/autostart
Content-Type: application/json

{
  "appname": "mylogger",
  "autostart": true
}
```

### Correct common REST example (no `appname` in body)

```http
PUT /cloud/apps/mylogger/autostart
Content-Type: application/json

{
  "autostart": true
}
```

```http
PUT /cloud/apps/mylogger/autostart
Content-Type: application/json

{
  "autostart": false
}
```

---

## Visual overview

```text
PUT /cloud/apps/{appname}/autostart
│
├─ BOTH devices
│  ├─ path parameter {appname}
│  └─ body field autostart
│
├─ Only FXR 60/90 — CHANGE REQUIRED
│  └─ remove body field appname + update examples (no appname in example)
│
└─ FX9600
   └─ no changes required
```

---

## Verdict

**DIFF** — Shared path `{appname}` + body `autostart`. **FXR 60/90 must remove body `appname` and fix examples** so examples only show `autostart`. FX9600: no changes. (MQTT stays in separate MQTT docs.)
