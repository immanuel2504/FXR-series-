# `/cloud/apps/{appname}/pass-through`

_Source priority: Grok audit workbook_

- **PUT** - Send Request to Userapp (`setReqtouserapp`)

1 example(s) exported from the spec, 4 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-apps-appname-pass-through/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `PUT/request.set_reqToUserapp.json` | PUT | request | `set_reqToUserapp` | in-spec | yes |  |
| `PUT/request.set_reqToUserapp_command.PROPOSED.json` | PUT | request | `set_reqToUserapp_command` | proposed | yes | Command message variant (Grok Medium #12) |
| `PUT/request.set_reqToUserapp_reload.PROPOSED.json` | PUT | request | `set_reqToUserapp_reload` | proposed | yes | Alternate userapp payload |
| `PUT/response.200.app_reply.PROPOSED.json` | PUT | response 200 | `app_reply` | proposed | yes | App-defined response shape |
| `parameters.PROPOSED.json` | - | parameters | `-` | proposed | yes | Suggested path/query parameter examples |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X PUT "https://$READER/cloud/apps/mylogger/pass-through" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_reqToUserapp.json

```

Path parameter values above come from `parameters.PROPOSED.json`; substitute your own.

## Folding a file back into the spec

Add under the operation `examples:` map in `FXR90-rest-api.yaml`, drop `.PROPOSED`:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file
```

Then run `python ../validate_pack.py cloud-apps-appname-pass-through`.
