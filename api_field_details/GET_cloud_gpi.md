# GET /cloud/gpi — clear issue notes

**Recheck status:** PARTIAL  
**Side:** RESPONSE  
**Sources:** `FXR90-rest-api.yaml` + `openapi.yaml`

---

## What is the issue?

Same API: `GET /cloud/gpi` returns a map of pin → state.

| Pin | FXR 60/90 | FX9600 |
|---|---|---|
| `1` | yes | yes |
| `2` | yes | yes |
| `3` | yes | yes |
| `4` | **yes** | **no** |

**PARTIAL** because FXR has **4 GPI pins**; FX9600 has **3**.

**Scenario:** `response["4"]` works on FXR; not present on FX9600.

**Common scheme:** pins `1`–`3` shared; pin `4` = Applies to FXR 60/90 only.
