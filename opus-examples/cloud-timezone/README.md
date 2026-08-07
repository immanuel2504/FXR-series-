# `/cloud/timeZone`

- **GET** - Retrieves the reader timezone (`getTimezone`)
- **PUT** - Sets the timezone (`setTimezone`)

1 example(s) exported from the spec, 3 proposed.

> **Note.** timeZone is a strict enum of GMT-offset strings such as '(GMT+05:30) Chennai, Kolkata, Mumbai, New Delhi'. IANA names like 'Asia/Kolkata' are invalid.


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
| `GET/response.200.india.PROPOSED.json` | GET | response 200 | `india` | proposed | yes | IST - value must match the timeZone enum exactly |
| `GET/response.200.utc.PROPOSED.json` | GET | response 200 | `utc` | proposed | yes | UTC |
| `PUT/request.set_timeZone.json` | PUT | request | `set_timeZone` | in-spec | yes |  |
| `PUT/request.set_timeZone_utc.PROPOSED.json` | PUT | request | `set_timeZone_utc` | proposed | yes | UTC - value must match the timeZone enum exactly |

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

Add the payload under the operation's `examples:` map in `FXR90-rest-api.yaml`, using the
example name from the table above and dropping the `.PROPOSED` marker:

```yaml
      examples:
        <example_name>:
          summary: <summary from the table>
          value:
            # contents of the .json file, indented to here
```

Then re-run `python ../validate_pack.py cloud-timezone` to confirm it still validates.
