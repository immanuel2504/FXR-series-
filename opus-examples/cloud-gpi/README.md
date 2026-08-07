# `/cloud/gpi`

- **GET** - Get GPI Status (`getGPIStatus`)

0 example(s) exported from the spec, 2 proposed.


## Method folders

Examples are split by HTTP method:

```
cloud-gpi/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.all_low.PROPOSED.json` | GET | response 200 | `all_low` | proposed | yes | No input asserted |
| `GET/response.200.port_3_asserted.PROPOSED.json` | GET | response 200 | `port_3_asserted` | proposed | yes | GPI 3 driven HIGH by an external sensor |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/gpi" \
  -H "Authorization: Bearer $TOKEN"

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

Then re-run `python ../validate_pack.py cloud-gpi` to confirm it still validates.
