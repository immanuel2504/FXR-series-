# `/cloud/apps/install`

- **PUT** - Install user application (`setInstalluserapp`)

1 example(s) exported from the spec, 2 proposed.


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
| `PUT/request.set_installUserapp_no_auth.PROPOSED.json` | PUT | request | `set_installUserapp_no_auth` | proposed | yes | Open HTTPS host, no credentials |
| `PUT/request.set_installUserapp_pinned_ca.PROPOSED.json` | PUT | request | `set_installUserapp_pinned_ca` | proposed | yes | HTTPS with TLS peer verification and retry |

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

Add the payload under the operation's `examples:` map in `FXR90-rest-api.yaml`, using the
example name from the table above and dropping the `.PROPOSED` marker:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file, indented to here
```

Then re-run `python ../validate_pack.py cloud-apps-install` to confirm it still validates.
