# `/cloud/pass-through`

_Source priority: Grok audit workbook_

- **PUT** - Pass-through command (`setPassthru`)

2 example(s) exported from the spec, 2 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-pass-through/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `PUT/request.set_passthru.json` | PUT | request | `set_passthru` | in-spec | yes |  |
| `PUT/request.status.json` | PUT | request | `status` | in-spec | yes |  |
| `PUT/request.set_passthru_version.PROPOSED.json` | PUT | request | `set_passthru_version` | proposed | yes | Extra RC payload (Grok Nice Multi Already OK polish) |
| `PUT/response.200.rc_status.PROPOSED.json` | PUT | response 200 | `rc_status` | proposed | yes | Raw RC reply |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X PUT "https://$READER/cloud/pass-through" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_passthru.json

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

Then run `python ../validate_pack.py cloud-pass-through`.
