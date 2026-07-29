# GET /cloud/certificates — clear issue notes

**Recheck status:** DIFF (P0)  
**Side:** RESPONSE  
**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## What is the issue? (read this first)

**Field names are the same.** The DIFF is the **response wrapper**.

| | FXR 60/90 | FX9600 |
|---|---|---|
| Fields | name, type, installTime, issuerName, publickey, serial, subjectName, validityStart, validityEnd | **same** |
| Wrapper | **array** of cert objects | **single** cert object (per OpenAPI) |

Excel shows `$[].name` vs `name` for that reason — **not** missing fields.

---

## Scenario

### FXR

```json
[
  { "name": "ReaderMain", "type": "server", "serial": "410835777", "...": "..." },
  { "name": "AppCert", "type": "app", "...": "..." }
]
```

```text
response[0].name  → works
```

### FX9600 (schema)

```json
{
  "name": "Reader Main Certificates",
  "type": "server",
  "serial": "410835777",
  "...": "..."
}
```

```text
response[0].name  → breaks
response.name     → works
```

---

## Common scheme

Prefer **array of certs** on both (or document single-object + client adapter).

---

## Verdict

**DIFF** — same fields; **array vs object** response shape.
