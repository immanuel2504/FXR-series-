# `/cloud/pass-through`

- **PUT** - Pass-through command (`setPassthru`)

2 example(s) exported from the spec, 1 proposed.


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
| `PUT/response.200.rc_status.PROPOSED.json` | PUT | response 200 | `rc_status` | proposed | yes | Raw reply for component RC, payload 'status' |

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

Add the payload under the operation's `examples:` map in `FXR90-rest-api.yaml`, using the
example name from the table above and dropping the `.PROPOSED` marker:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file, indented to here
```

Then re-run `python ../validate_pack.py cloud-pass-through` to confirm it still validates.
