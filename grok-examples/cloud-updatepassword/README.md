# `/cloud/updatePassword`

_Source priority: Grok audit workbook_

- **PUT** - Updates the local REST login password (`updatePassword`)

2 example(s) exported from the spec, 0 proposed (Grok gaps).

| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `PUT.request.set_password.json` | PUT | request | `set_password` | in-spec | yes |  |
| `PUT.request.set_password_rfidadm.json` | PUT | request | `set_password_rfidadm` | in-spec | yes |  |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X PUT "https://$READER/cloud/updatePassword" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT.request.set_password.json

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

Then run `python ../validate_pack.py cloud-updatepassword`.
