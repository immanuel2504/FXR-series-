# GET /cloud/network RESPONSE — FX9600 (full tree)

```text
`- body: oneOf
   |- [oneOf#0]: object
   |  |- hostName: string
   |  |- ipAddress: string
   |  |- gatewayAddress: string
   |  |- subnetMask: string
   |  |- dnsAddress: string
   |  |- dhcp: boolean
   |  `- macAddress: string
   |- [oneOf#1]: object
   |  |- hostName: string
   |  `- networkInterface: object
   |     |- eth0: object
   |     |  |- IPV4: object
   |     |  |  |- dhcp: boolean
   |     |  |  |- ipAddress: string
   |     |  |  |- subnetMask: string
   |     |  |  |- gatewayAddress: string
   |     |  |  |- dnsAddress: string
   |     |  |  `- domainName: string
   |     |  |- IPV6: object
   |     |  |  |- dhcp: boolean
   |     |  |  |- ipAddress: string
   |     |  |  |- gatewayAddress: string
   |     |  |  |- dnsAddress: string
   |     |  |  `- domainName: string
   |     |  |- Status: string,enum=connected|unavailable
   |     |  |- isEnabled: boolean
   |     |  |- macAddress: string
   |     |  `- security: object
   |     |     |- securityType: string
   |     |     |- authentication: string
   |     |     |- innerAuthentication: string
   |     |     `- certificates: string
   |     `- mlan0: object
   |        |- IPV4: object
   |        |  |- dhcp: boolean
   |        |  |- ipAddress: string
   |        |  |- subnetMask: string
   |        |  |- gatewayAddress: string
   |        |  |- dnsAddress: string
   |        |  `- domainName: string
   |        |- IPV6: object
   |        |  |- dhcp: boolean
   |        |  |- ipAddress: string
   |        |  |- gatewayAddress: string
   |        |  |- dnsAddress: string
   |        |  `- domainName: string
   |        |- Status: string,enum=connected|disconnected
   |        |- isEnabled: boolean
   |        |- macAddress: string
   |        `- accesspoint: object
   |           |- essid: string
   |           |- status: string,enum=connected|disconnected
   |           |- signalstrength: string
   |           |- autoConn: boolean
   |           `- ipaddress: string
   |- [oneOf#2]: object
   |  |- hostName: string
   |  `- networkInterface: object
   |     `- eth0: object
   |        |- IPV4: object
   |        |  |- dhcp: boolean
   |        |  |- ipAddress: string
   |        |  |- subnetMask: string
   |        |  |- gatewayAddress: string
   |        |  |- dnsAddress: string
   |        |  `- domainName: string
   |        |- IPV6: object
   |        |  |- dhcp: boolean
   |        |  |- ipAddress: string
   |        |  |- gatewayAddress: string
   |        |  |- dnsAddress: string
   |        |  `- domainName: string
   |        |- Status: string,enum=connected|unavailable
   |        |- isEnabled: boolean
   |        |- macAddress: string
   |        `- security: object
   |           |- securityType: string
   |           |- authentication: string
   |           |- innerAuthentication: string
   |           `- certificates: string
   `- [oneOf#3]: object
      |- hostName: string
      `- networkInterface: object
         `- mlan0: object
            |- IPV4: object
            |  |- dhcp: boolean
            |  |- ipAddress: string
            |  |- subnetMask: string
            |  |- gatewayAddress: string
            |  |- dnsAddress: string
            |  `- domainName: string
            |- IPV6: object
            |  |- dhcp: boolean
            |  |- ipAddress: string
            |  |- gatewayAddress: string
            |  |- dnsAddress: string
            |  `- domainName: string
            |- Status: string,enum=connected|disconnected
            |- isEnabled: boolean
            |- macAddress: string
            `- accesspoint: object
               |- essid: string
               |- status: string,enum=connected|disconnected
               |- signalstrength: string
               |- autoConn: boolean
               `- ipaddress: string
```
