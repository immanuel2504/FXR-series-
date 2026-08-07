# `/cloud/mode`

_Source priority: Grok audit workbook_

- **GET** - Retrieves the operating mode (`getMode`)
- **PUT** - Updates the reader's operating mode (`setMode`)

6 example(s) exported from the spec, 7 proposed (Grok gaps).

> **Note.** Grok High: only SIMPLE and CUSTOM demonstrated. Proposed adds INVENTORY / PORTAL / CONVEYOR and GET response samples per mode type.


## Method folders

Examples are split by HTTP method:

```
cloud-mode/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/request.default_configured_only.json` | GET | request | `default_configured_only` | in-spec | yes | Configured values only (default) |
| `GET/request.verbose_full.json` | GET | request | `verbose_full` | in-spec | yes | Entire configuration including defaults |
| `GET/response.200.inline.json` | GET | response 200 | `inline` | in-spec | yes |  |
| `GET/response.200.SIMPLE.PROPOSED.json` | GET | response 200 | `SIMPLE` | proposed | yes | Grok Present-but-Improve #2 — SIMPLE response sample |
| `GET/response.200.INVENTORY.PROPOSED.json` | GET | response 200 | `INVENTORY` | proposed | yes | INVENTORY response sample |
| `GET/response.200.PORTAL.PROPOSED.json` | GET | response 200 | `PORTAL` | proposed | yes | PORTAL response sample |
| `PUT/request.set_mode.json` | PUT | request | `set_mode` | in-spec | yes |  |
| `PUT/request.set_mode_default_FXR90.json` | PUT | request | `set_mode_default_FXR90` | in-spec | yes |  |
| `PUT/request.set_mode_TAG_FOCUS.json` | PUT | request | `set_mode_TAG_FOCUS` | in-spec | yes |  |
| `PUT/request.set_mode_INVENTORY.PROPOSED.json` | PUT | request | `set_mode_INVENTORY` | proposed | yes | INVENTORY — Grok Present-but-Improve #1 (missing mode type) |
| `PUT/request.set_mode_PORTAL.PROPOSED.json` | PUT | request | `set_mode_PORTAL` | proposed | yes | PORTAL — dock-door style |
| `PUT/request.set_mode_CONVEYOR.PROPOSED.json` | PUT | request | `set_mode_CONVEYOR` | proposed | yes | CONVEYOR — fast single-stream |
| `PUT/request.set_mode_SIMPLE_minimal.PROPOSED.json` | PUT | request | `set_mode_SIMPLE_minimal` | proposed | yes | Minimal SIMPLE body |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/mode" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @GET/request.default_configured_only.json

curl -sk -X PUT "https://$READER/cloud/mode" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_mode.json

```

## Folding a file back into the spec

Add under the operation `examples:` map in `FXR90-rest-api.yaml`, drop `.PROPOSED`:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file
```

Then run `python ../validate_pack.py cloud-mode`.
