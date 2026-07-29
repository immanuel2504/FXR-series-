# GET /cloud/network RESPONSE — FXR 60/90 (full tree)

```text
`- body: object
   |- hostName: string
   `- networkInterface: object
      |- eth0: object
      |  |- IPV4: object
      |  |  |- dhcp: boolean
      |  |  |- ipAddress: string
      |  |  |- gatewayAddress: string
      |  |  |- subnetMask: string
      |  |  |- dnsAddress: string
      |  |  `- domainName: string
      |  |- IPV6: object
      |  |  |- dhcp: boolean
      |  |  |- ipAddress: string
      |  |  |- gatewayAddress: string
      |  |  |- prefix: string
      |  |  |- dnsAddress: string
      |  |  `- domainName: string
      |  |- security: object
      |  |  |- securityType: string,enum=802_1xEAP
      |  |  |- authentication: string
      |  |  |- innerAuthentication: string
      |  |  |- username: string
      |  |  |- password: string
      |  |  `- certificate: string
      |  |- Status: string
      |  |- isEnabled: boolean
      |  `- macAddress: string
      |- mlan0: object
      |  |- IPV4: object
      |  |  |- dhcp: boolean
      |  |  |- ipAddress: string
      |  |  |- gatewayAddress: string
      |  |  |- subnetMask: string
      |  |  |- dnsAddress: string
      |  |  `- domainName: string
      |  |- IPV6: object
      |  |  |- dhcp: boolean
      |  |  |- ipAddress: string
      |  |  |- gatewayAddress: string
      |  |  |- prefix: string
      |  |  |- dnsAddress: string
      |  |  `- domainName: string
      |  |- accesspoint: object
      |  |  |- essid: string
      |  |  |- autoConn: boolean
      |  |  |- status: string
      |  |  `- security: object
      |  |     |- securityType: string,enum=WPA2Personal|WPA2Enterprise|WPA3Personal|WPA3Enterprise
      |  |     |- WPA2Personal: object
      |  |     |  `- password: string
      |  |     |- WPA3Personal: object
      |  |     |  `- password: string
      |  |     |- WPA2Enterprise: object
      |  |     |  |- authentication: string
      |  |     |  |- innerAuthentication: string
      |  |     |  |- username: string
      |  |     |  |- password: string
      |  |     |  `- certificate: string
      |  |     `- WPA3Enterprise: object
      |  |        |- authentication: string
      |  |        |- innerAuthentication: string
      |  |        |- username: string
      |  |        |- password: string
      |  |        `- certificate: string
      |  |- Status: string
      |  |- isEnabled: boolean
      |  `- macAddress: string
      |- bnep0: object
      |  |- ipAddress: string
      |  |- subnetMask: string
      |  |- dhcpStartAddress: string
      |  |- dhcpEndAddress: string
      |  |- deviceDiscoverableName: string
      |  |- isDiscoverable: boolean
      |  |- isPairable: boolean
      |  |- passKey: string
      |  |- usePassKey: boolean
      |  |- Status: string
      |  |- isEnabled: boolean
      |  `- macAddress: string
      |- wan0: object
      |  |- activeSim: string,enum=psim|esim
      |  |- psim: object
      |  |  |- apn: string
      |  |  |- preferredNetworkType: string
      |  |  |- enableIPv6: boolean
      |  |  |- enablePin: boolean
      |  |  |- enableRoaming: boolean
      |  |  |- currentDataClass: string
      |  |  |- highestAvailableDataClass: string
      |  |  |- currentServiceProvider: string
      |  |  |- registerState: string
      |  |  |- packetServiceState: string
      |  |  |- internetAccess: boolean
      |  |  |- simState: string
      |  |  |- signalBar: number
      |  |  |- rssi: string
      |  |  |- rsrp: string
      |  |  |- rsrq: string
      |  |  `- snr: string
      |  |- esim: object
      |  |  |- apn: string
      |  |  |- preferredNetworkType: string
      |  |  |- enableIPv6: boolean
      |  |  |- enablePin: boolean
      |  |  |- enableRoaming: boolean
      |  |  |- currentDataClass: string
      |  |  |- highestAvailableDataClass: string
      |  |  |- currentServiceProvider: string
      |  |  |- registerState: string
      |  |  |- packetServiceState: string
      |  |  |- internetAccess: boolean
      |  |  |- simState: string
      |  |  |- signalBar: number
      |  |  |- rssi: string
      |  |  |- rsrp: string
      |  |  |- rsrq: string
      |  |  `- snr: string
      |  |- Status: string
      |  |- isEnabled: boolean
      |  `- macAddress: string
      `- uap0: object
         |- ssid: string
         |- ssidPassword: string
         |- isHidden: boolean
         |- securityType: string,enum=WPA2Personal|WPA3Personal
         |- Clients: array
         |  `- []: object
         |     |- hostName: string
         |     |- IP: string
         |     `- MAC: string
         |- Status: string
         |- isEnabled: boolean
         `- macAddress: string
```
