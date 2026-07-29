# DELETE /cloud/certificates/{certname} — clear issue notes

**Recheck status:** DIFF (P0)  
**Side:** REQUEST  
**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## What is the issue? (read this first)

**Same meaning:** delete certificate by path `{certname}` + `type` (`client` or `app`).  
**DIFF:** where `type` is sent.

| | FXR 60/90 | FX9600 |
|---|---|---|
| Path `{certname}` | Yes | Yes |
| `type` | **query** `?type=app` | **JSON body** `{ "type": "app" }` |

Excel “Only FX9600: `type`” means **body** field. FXR has `type` as **query**, not body.

---

## Scenario

Delete app cert `AppCert`.

### FXR

```http
DELETE /cloud/certificates/AppCert?type=app
```

### FX9600

```http
DELETE /cloud/certificates/AppCert
Content-Type: application/json

{ "type": "app" }
```

One client style fails on the other device.

---

## Common scheme

Pick one place for `type` on both (query `?type=` **or** always JSON body) and align.

---

## Verdict

**DIFF** — same `type` meaning; **query vs body** location.
