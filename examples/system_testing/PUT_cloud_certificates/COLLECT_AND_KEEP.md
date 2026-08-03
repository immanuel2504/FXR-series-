# Details to collect and keep — Install Certificate

| What you need | Example | Used in |
|---|---|---|
| Certificate name on reader | `AWS_CLIENT` | `name` / `{certname}` |
| Certificate type | `client` / `server` / `app` | `type` |
| PFX download URL | `https://files.example.com/dock01.pfx` | `url` |
| Transfer auth | `NONE` or `BASIC` | `authenticationType` |
| Download username/password | (if BASIC) | `options.username` / `options.password` |
| PFX password | (if PFX protected) | `pfxPassword` |
| Reader can reach URL? | same LAN / internet | network check |
| After install | serial, validityEnd | from `GET /cloud/certificates` |

## Site worksheet

```text
Reader IP: _______________
Cert name: _______________
Type: client / server / app
PFX URL: _______________
Auth: NONE / BASIC
PFX password: (keep secure, not in git)
Verify: GET /cloud/certificates → name present, validityEnd OK
```
