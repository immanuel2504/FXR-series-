# `/cloud/status`

_Source priority: Grok audit workbook_

- **GET** - Retrieves reader operational statistics (`getStatus`)

1 example(s) exported from the spec, 1 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-status/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.inline.json` | GET | response 200 | `inline` | in-spec | yes |  |
| `GET/response.200.running.PROPOSED.json` | GET | response 200 | `running` | proposed | yes | Radio active variant (Grok Nice-to-Have idle vs running) |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/status" \
  -H "Authorization: Bearer $TOKEN"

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

Then run `python ../validate_pack.py cloud-status`.
