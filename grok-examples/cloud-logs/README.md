# `/cloud/logs`

_Source priority: Grok audit workbook_

- **GET** - Retrieves reader log configuration (`getLogs`)
- **PUT** - Updates reader log configuration (`setLogs`)

2 example(s) exported from the spec, 2 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-logs/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.inline.json` | GET | response 200 | `inline` | in-spec | yes |  |
| `PUT/request.set_logs.json` | PUT | request | `set_logs` | in-spec | yes |  |
| `PUT/request.set_logs_debug_all.PROPOSED.json` | PUT | request | `set_logs_debug_all` | proposed | yes | DEBUG + packet log on (Grok Medium #11) |
| `PUT/request.set_logs_back_to_info.PROPOSED.json` | PUT | request | `set_logs_back_to_info` | proposed | yes | INFO + packet log off |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/logs" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/logs" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_logs.json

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

Then run `python ../validate_pack.py cloud-logs`.
