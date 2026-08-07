# `/cloud/mode`

- **GET** - Retrieves the operating mode (`getMode`)
- **PUT** - Updates the reader's operating mode (`setMode`)

6 example(s) exported from the spec, 4 proposed.

> **Note.** operatingMode.v1.type accepts SIMPLE, INVENTORY, PORTAL, CONVEYOR and CUSTOM. The spec only demonstrates SIMPLE and CUSTOM, so the proposed files add the missing mode types.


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
| `PUT/request.set_mode.json` | PUT | request | `set_mode` | in-spec | yes |  |
| `PUT/request.set_mode_default_FXR90.json` | PUT | request | `set_mode_default_FXR90` | in-spec | yes |  |
| `PUT/request.set_mode_TAG_FOCUS.json` | PUT | request | `set_mode_TAG_FOCUS` | in-spec | yes |  |
| `PUT/request.set_mode_INVENTORY.PROPOSED.json` | PUT | request | `set_mode_INVENTORY` | proposed | yes | INVENTORY mode - highest read rate, minimal tuning |
| `PUT/request.set_mode_PORTAL.PROPOSED.json` | PUT | request | `set_mode_PORTAL` | proposed | yes | PORTAL mode - GPI-triggered dock door read |
| `PUT/request.set_mode_CONVEYOR.PROPOSED.json` | PUT | request | `set_mode_CONVEYOR` | proposed | yes | CONVEYOR mode - single fast-moving item stream |
| `PUT/request.set_mode_SIMPLE_minimal.PROPOSED.json` | PUT | request | `set_mode_SIMPLE_minimal` | proposed | yes | Smallest accepted body - everything else falls back to defaults |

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

Add the payload under the operation's `examples:` map in `FXR90-rest-api.yaml`, using the
example name from the table above and dropping the `.PROPOSED` marker:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file, indented to here
```

Then re-run `python ../validate_pack.py cloud-mode` to confirm it still validates.
