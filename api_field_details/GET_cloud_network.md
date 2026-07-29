# GET /cloud/network — notes

**Status:** PARTIAL (REQUEST + RESPONSE)

## Confirmed RESPONSE diff tree

`	ext
GET /cloud/network
- response body
   |
   +-- FX9600
   |   - oneOf
   |       +-- oneOf#0  (flat: dhcp/ipAddress/gatewayAddress/subnetMask/dnsAddress/macAddress)
   |       +-- oneOf#1  eth0 + mlan0
   |       +-- oneOf#2  eth0 only
   |       - oneOf#3  mlan0 only
   |
   -- FXR 60/90
       - networkInterface
           +-- eth0
           +-- mlan0
           +-- bnep0          << FXR only
           +-- wan0           << FXR only (psim / esim)
           - uap0            << FXR only
`

## REQUEST
- FXR: no body
- FX9600: { interface: all | eth0 | mlan0 }

## Full trees
- [FXR full tree](GET_cloud_network_FXR_tree.md)
- [FX9600 full tree](GET_cloud_network_FX9600_tree.md)
