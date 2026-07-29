# PUT /cloud/apps/{appname}/uninstall — clear issue notes

**Recheck status:** DIFF  
**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`  
**Scope:** REST only (MQTT covered in separate MQTT docs)

---

## What is the issue? (read this first)

**Both devices pass the app name as a path parameter.**

```text
PUT /cloud/apps/{appname}/uninstall
```

Example:

```text
PUT /cloud/apps/mylogger/uninstall
```

Here `mylogger` is the app name in the **URL path** on **both** FXR 60/90 and FX9600.

| | FXR 60/90 | FX9600 |
|---|---|---|
| App name in path `{appname}` | **Yes** | **Yes** |
| Request body | **Remove** (not needed; app name is in path) | None — no changes required |

This is **not** “FX9600 missing appname.” Both take the app name in the **path**.

**Only FXR 60/90:** remove the request body for REST. MQTT body/docs stay in the separate MQTT documentation.

**FX9600:** already path-only — no changes required.

---

## Example (common REST)

```http
PUT /cloud/apps/mylogger/uninstall
```

---

## Visual overview

```text
PUT /cloud/apps/{appname}/uninstall
│
├─ BOTH devices
│  └─ path parameter {appname}  ← app name is here
│
└─ Only FXR 60/90
   └─ remove the request body (use path only for REST)
```

---

## Verdict

**DIFF** — App name is a **path parameter on both**, but FXR 60/90 still needs a change: **remove the request body**. FX9600: no changes. (MQTT stays in separate MQTT docs.)
