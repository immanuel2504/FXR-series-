# `/cloud/preSelection`

_Source priority: Grok audit workbook_

- **GET** - Returns whether the rxSawFilter is enabled or disabled
- **PUT** - Enables or disables the rxSawFilter

1 example(s) exported from the spec, 4 proposed (Grok gaps).

> **Note.** Grok suggested GET `{preSelection: true}`. GET enum is `enabled`/`disabled` (string). PUT uses boolean. Proposed files follow the schema.


## Method folders

Examples are split by HTTP method:

```
cloud-preselection/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.enabled.PROPOSED.json` | GET | response 200 | `enabled` | proposed | yes | Grok suggested boolean true; GET schema enum is enabled/disabled |
| `GET/response.200.disabled.PROPOSED.json` | GET | response 200 | `disabled` | proposed | yes | rxSawFilter bypassed |
| `PUT/request.set_preSelection.json` | PUT | request | `set_preSelection` | in-spec | yes |  |
| `PUT/request.enable_preSelection.PROPOSED.json` | PUT | request | `enable_preSelection` | proposed | yes | Enable (Grok Nice-to-Have boolean pair) |
| `PUT/request.disable_preSelection.PROPOSED.json` | PUT | request | `disable_preSelection` | proposed | yes | Disable |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/preSelection" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/preSelection" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_preSelection.json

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

Then run `python ../validate_pack.py cloud-preselection`.
