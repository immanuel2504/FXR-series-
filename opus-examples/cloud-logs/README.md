# `/cloud/logs`

- **GET** - Retrieves reader log configuration (`getLogs`)
- **PUT** - Updates reader log configuration (`setLogs`)

2 example(s) exported from the spec, 2 proposed.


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
| `PUT/request.set_logs_debug_all.PROPOSED.json` | PUT | request | `set_logs_debug_all` | proposed | yes | DEBUG on both components with packet logging on |
| `PUT/request.set_logs_back_to_info.PROPOSED.json` | PUT | request | `set_logs_back_to_info` | proposed | yes | Return to INFO and stop packet logging |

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

Add the payload under the operation's `examples:` map in `FXR90-rest-api.yaml`, using the
example name from the table above and dropping the `.PROPOSED` marker:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file, indented to here
```

Then re-run `python ../validate_pack.py cloud-logs` to confirm it still validates.
