# PUT /cloud/app-led — clear issue notes

**Recheck status:** DIFF  
**Priority:** P1  
**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## What is the issue? (read this first)

**Same feature on both devices. Different way to send the parameters.**

| | FXR 60/90 | FX9600 |
|---|---|---|
| Operation | `PUT /cloud/app-led` | `PUT /cloud/app-led` |
| Parameters | `color`, `flash`, `seconds` | `color`, `flash`, `seconds` |
| **Where they go** | **JSON request body** | **URL query parameters** |
| Request body | Yes | **No** (empty / not used) |

So this is **not** “FX9600 is missing `color` / `flash` / `seconds`”.  
Those fields **exist on FX9600 too** — they are just **not in the body**. They are query params.

That is why Excel can look confusing:

- “Only FXR” shows `color | flash | seconds` → those are **body** fields  
- “Only FX9600” looks empty → because FX9600 has **no body schema**; params are under `parameters` (query)

**Status = DIFF** because one client request format cannot work for both without an adapter.

---

## Examples

### FXR 60/90 (JSON body)

```http
PUT /cloud/app-led
Content-Type: application/json

{
  "color": "amber",
  "flash": true,
  "seconds": 60
}
```

### FX9600 (query string)

```http
PUT /cloud/app-led?color=amber&seconds=60&flash=true
```

(no JSON body)

---

## Field meaning (same on both)

| Field | Meaning | FXR | FX9600 |
|---|---|---|---|
| `color` | LED color: `red`, `amber`, `green`, `off` | body | query (required) |
| `seconds` | How long the LED state lasts (`0` = indefinite / until next set) | body | query (required) |
| `flash` | Whether the LED blinks | body | query (optional) |

---

## Visual overview

```text
PUT /cloud/app-led
│
├─ SAME meaning
│  ├─ color
│  ├─ seconds
│  └─ flash
│
├─ FXR 60/90  →  send as JSON BODY
│     { "color", "flash", "seconds" }
│
└─ FX9600     →  send as QUERY PARAMS
      ?color=&seconds=&flash=
```

```mermaid
flowchart TB
  ROOT["PUT /cloud/app-led"]
  SAME["Same fields<br/>color · seconds · flash"]
  FXR["FXR 60/90<br/>JSON body"]
  FX["FX9600<br/>query parameters"]
  ROOT --> SAME
  SAME --> FXR
  SAME --> FX
```

---

## Why Excel marks DIFF

| Excel column | What you see | What it really means |
|---|---|---|
| Field status | DIFF | Wire format differs (body vs query) |
| Only FXR | `color \| flash \| seconds` | Present as **request body** properties |
| Only FX9600 | empty | **No body fields**; same names are **query params** |
| Recommendation | Needs adapter… | Prefer one common style + map for the other device |

---

## For common API reference / developers

1. **Document one preferred common style** (recommended: JSON body `{ color, flash, seconds }`).  
2. Mark **Applies to**:
   - Body style → FXR 60/90 (native)  
   - Query style → FX9600 (native)  
3. **Adapter:** if the common client always sends a body, map body → query when talking to FX9600.

---

## Verdict

**DIFF** — Parameter names match (`color`, `flash`, `seconds`), but **location differs**: JSON body on FXR 60/90 vs query parameters on FX9600. A shared client needs an adapter or dual request profiles.
