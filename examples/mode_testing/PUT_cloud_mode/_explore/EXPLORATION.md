# Explore PUT /cloud/mode first

Goal: learn real reader behavior before freezing OpenAPI examples.

## Prep

1. Login → get bearer token (`GET /cloud/localRestLogin`)
2. Stop inventory if running (`PUT /cloud/stop`)
3. Optionally note current mode (`GET /cloud/mode`)

## Round 1 — How required is `type`?

| Order | File | Question |
|---|---|---|
| 1 | `00_empty_object.json` | Does `{}` work? |
| 2 | `00_without_type_query_only.json` | Works without `type`? |
| 3 | `00_type_only_SIMPLE.json` | Is `type` alone enough? |

Record for each: HTTP status + response body.

| File | Status | Body | Notes |
|---|---|---|---|
| empty `{}` |  |  |  |
| without type |  |  |  |
| type only SIMPLE |  |  |  |

**Schema says:** `type` is required, default `SIMPLE`.  
**Exploration says:** whatever the reader actually returns.

## Round 2 — Mode type alone

| File | Mode |
|---|---|
| `00_type_only_SIMPLE.json` | SIMPLE |
| `00_type_only_INVENTORY.json` | INVENTORY |
| `00_type_only_PORTAL.json` | PORTAL |
| `00_type_only_CONVEYOR.json` | CONVEYOR |
| `00_type_only_CUSTOM.json` | CUSTOM |

After each PUT, call `GET /cloud/mode` and check returned `type`.

## Round 3 — Field-focused examples (main folder)

Test `../01_...` through `../15_...` one by one.

For each:
1. `PUT /cloud/stop` (if needed)
2. `PUT /cloud/mode` with that JSON
3. `GET /cloud/mode` to verify what was applied
4. Mark Pass / Fail

## curl template

```bash
curl -k -X PUT "https://<reader-ip>/cloud/mode" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d @00_type_only_SIMPLE.json
```

```bash
curl -k -X GET "https://<reader-ip>/cloud/mode" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d "{\"verbose\": true}"
```

## What we decide after exploration

- Must `type` always be present in docs? (likely yes)
- Can field-only examples stay minimal?
- Which of 01–15 actually work on FXR90?
- Only then add passing examples into `FXR90-rest-api.yaml`
