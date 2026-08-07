# `/cloud/apps/install`

_Source priority: Grok audit workbook_

- **PUT** - Install user application (`setInstalluserapp`)

1 example(s) exported from the spec, 2 proposed (Grok gaps).


## Method folders

Examples are split by HTTP method:

```
cloud-apps-install/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `PUT/request.set_installUserapp.json` | PUT | request | `set_installUserapp` | in-spec | yes |  |
| `PUT/request.set_installUserapp_no_auth.PROPOSED.json` | PUT | request | `set_installUserapp_no_auth` | proposed | yes | NONE auth (Grok Medium #7) |
| `PUT/request.set_installUserapp_pinned_ca.PROPOSED.json` | PUT | request | `set_installUserapp_pinned_ca` | proposed | yes | BASIC + TLS pin |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X PUT "https://$READER/cloud/apps/install" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_installUserapp.json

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

Then run `python ../validate_pack.py cloud-apps-install`.
