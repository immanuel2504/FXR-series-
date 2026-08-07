# `/cloud/config`

- **GET** - Retrieves reader configuration (`getConfig`)
- **PUT** - Updates reader configuration (`setConfigMqtt`)

13 example(s) exported from the spec, 1 proposed. **1 fail schema validation.**

> **Note.** SCHEMA DEFECT on GET: GetConfigResponse.GPIO-LED is a oneOf containing only `type: string`, so it cannot represent a configured GPIO-LED - yet the in-spec example supplies an object. Add GPIOLEDConfig.v1 as a second oneOf alternative (the same schema PUT /cloud/config already accepts). The proposed response example here uses the NOT_CONFIGURED string, which is valid today.


## Method folders

Examples are split by HTTP method:

```
cloud-config/
  GET/     # GET request/response examples
  PUT/     # PUT request/response examples
  DELETE/  # when present
```
| File | Method | Direction | Example name | Origin | Valid | Summary |
|---|---|---|---|---|---|---|
| `GET/response.200.inline.json` | GET | response 200 | `inline` | in-spec | NO | $.GPIO-LED: expected string, got dict |
| `GET/response.200.gpio_led_not_configured.PROPOSED.json` | GET | response 200 | `gpio_led_not_configured` | proposed | yes | Valid under the current schema: GPIO-LED is the NOT_CONFIGURED sentinel string |
| `PUT/request.set_config_data_mqtt_async.json` | PUT | request | `set_config_data_mqtt_async` | in-spec | yes |  |
| `PUT/request.set_config_data_aws.json` | PUT | request | `set_config_data_aws` | in-spec | yes |  |
| `PUT/request.set_config_data_azure_mqtt.json` | PUT | request | `set_config_data_azure_mqtt` | in-spec | yes |  |
| `PUT/request.set_config_data_clear.json` | PUT | request | `set_config_data_clear` | in-spec | yes |  |
| `PUT/request.set_config_data_httpPost.json` | PUT | request | `set_config_data_httpPost` | in-spec | yes |  |
| `PUT/request.set_config_data_mqtt.json` | PUT | request | `set_config_data_mqtt` | in-spec | yes |  |
| `PUT/request.set_config_data_tcp_ip.json` | PUT | request | `set_config_data_tcp_ip` | in-spec | yes |  |
| `PUT/request.set_config_data_websocket.json` | PUT | request | `set_config_data_websocket` | in-spec | yes |  |
| `PUT/request.set_config_global_batching.json` | PUT | request | `set_config_global_batching` | in-spec | yes |  |
| `PUT/request.set_config_global_retention.json` | PUT | request | `set_config_global_retention` | in-spec | yes |  |
| `PUT/request.set_config_management_events.json` | PUT | request | `set_config_management_events` | in-spec | yes |  |
| `PUT/request.set_config_gpio_led.json` | PUT | request | `set_config_gpio_led` | in-spec | yes |  |

## Trying these against a reader

```bash
READER=10.0.0.42
TOKEN=$(curl -sk -u admin:PASSWORD https://$READER/cloud/localRestLogin | jq -r .message)

curl -sk -X GET "https://$READER/cloud/config" \
  -H "Authorization: Bearer $TOKEN"

curl -sk -X PUT "https://$READER/cloud/config" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d @PUT/request.set_config_data_mqtt_async.json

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

Then re-run `python ../validate_pack.py cloud-config` to confirm it still validates.
