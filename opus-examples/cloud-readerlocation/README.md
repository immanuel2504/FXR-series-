# `/cloud/readerLocation`

- **GET** - Gets the GPS coordinates (lat/long) (`getGpsCoordinates`)

0 example(s) exported from the spec, 2 proposed.


## Method folders

Examples are split by HTTP method:

```
cloud-readerlocation/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.fix_acquired.PROPOSED.json` | GET | response 200 | `fix_acquired` | proposed | yes | GPS fix available - latitude and longitude are strings |
| `GET/response.200.no_fix.PROPOSED.json` | GET | response 200 | `no_fix` | proposed | yes | No satellites locked yet |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/readerLocation" \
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

Then re-run `python ../validate_pack.py cloud-readerlocation` to confirm it still validates.
