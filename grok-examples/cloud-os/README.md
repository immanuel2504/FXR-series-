# `/cloud/os`

_Source priority: Grok audit workbook_

- **PUT** - Updates OS software on device (`setOs`)

1 example(s) exported from the spec, 3 proposed (Grok gaps).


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
| `PUT/request.set_os_basic_auth.PROPOSED.json` | PUT | request | `set_os_basic_auth` | proposed | yes | HTTPS + BASIC (Grok Medium #6) |
| `PUT/request.set_os_scp.PROPOSED.json` | PUT | request | `set_os_scp` | proposed | yes | SCP transfer |
| `PUT/request.set_os_https_pinned_ca.PROPOSED.json` | PUT | request | `set_os_https_pinned_ca` | proposed | yes | HTTPS with pinned CA + retry |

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

Add under the operation `examples:` map in `FXR90-rest-api.yaml`, drop `.PROPOSED`:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file
```

Then run `python ../validate_pack.py cloud-os`.
