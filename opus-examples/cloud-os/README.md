# `/cloud/os`

- **PUT** - Updates OS software on device (`setOs`)

1 example(s) exported from the spec, 3 proposed.


## Method folders

Examples are split by HTTP method:

```
cloud-os/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `PUT/request.set_os.json` | PUT | request | `set_os` | in-spec | yes |  |
| `PUT/request.set_os_basic_auth.PROPOSED.json` | PUT | request | `set_os_basic_auth` | proposed | yes | HTTPS download behind BASIC auth |
| `PUT/request.set_os_scp.PROPOSED.json` | PUT | request | `set_os_scp` | proposed | yes | SCP transfer from a staging host |
| `PUT/request.set_os_https_pinned_ca.PROPOSED.json` | PUT | request | `set_os_https_pinned_ca` | proposed | yes | HTTPS with peer verification against an installed CA, plus retry |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X PUT "https://$READER/cloud/os" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_os.json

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

Then re-run `python ../validate_pack.py cloud-os` to confirm it still validates.
