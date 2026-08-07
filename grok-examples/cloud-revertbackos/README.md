# `/cloud/revertbackOS`

_Source priority: Grok audit workbook_

- **PUT** - Revert to previous OS version (`setRevertbackos`)

1 example(s) exported from the spec, 0 proposed (Grok gaps).

> **Note.** Grok audit asked to clarify empty body. SetRevertbackosRequest defines no properties — `{}` is intentional. Add a summary in the YAML rather than inventing fields.


## Method folders

Examples are split by HTTP method:

```
cloud-revertbackos/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `PUT/request.set_revertbackOS.json` | PUT | request | `set_revertbackOS` | in-spec | yes |  |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X PUT "https://$READER/cloud/revertbackOS" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_revertbackOS.json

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

Then run `python ../validate_pack.py cloud-revertbackos`.
