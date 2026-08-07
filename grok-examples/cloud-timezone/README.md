# `/cloud/timeZone`

_Source priority: Grok audit workbook_

- **GET** - Retrieves the reader timezone (`getTimezone`)
- **PUT** - Sets the timezone (`setTimezone`)

1 example(s) exported from the spec, 4 proposed (Grok gaps).

> **Note.** Grok Single Missing suggested `Asia/Kolkata`. That is NOT in the enum. Use `(GMT+05:30) Chennai, Kolkata, Mumbai, New Delhi` (GET) or `Kolkata` / `UTC` (PUT).


## Method folders

Examples are split by HTTP method:

```
cloud-timezone/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.india.PROPOSED.json` | GET | response 200 | `india` | proposed | yes | IST — Grok suggested Asia/Kolkata but schema requires this enum string |
| `GET/response.200.utc.PROPOSED.json` | GET | response 200 | `utc` | proposed | yes | UTC |
| `PUT/request.set_timeZone.json` | PUT | request | `set_timeZone` | in-spec | yes |  |
| `PUT/request.set_timeZone_utc.PROPOSED.json` | PUT | request | `set_timeZone_utc` | proposed | yes | UTC — Grok suggested Asia/Kolkata which is invalid for PUT enum short names too; use enum |
| `PUT/request.set_timeZone_kolkata_short.PROPOSED.json` | PUT | request | `set_timeZone_kolkata_short` | proposed | yes | Short enum form also accepted by PUT schema |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/timeZone" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/timeZone" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_timeZone.json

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

Then run `python ../validate_pack.py cloud-timezone`.
