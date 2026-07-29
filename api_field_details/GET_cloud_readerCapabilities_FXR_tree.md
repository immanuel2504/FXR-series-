# GET /cloud/readerCapabilities RESPONSE — FXR 60/90 (full tree)

```text
`- body: object
   `- capabilities: object
      |- antennas[]: array
      |  `- item: object
      |     |- port: integer
      |     `- type: string,enum=external|internal
      |- apiSupported: object
      |  `- versions[]: array
      |     `- item: object
      |        |- documentation: string
      |        `- version: string
      |- appLEDColors[]: array
      |  `- item: string
      |- asyncManagementEventsSupported: boolean
      |- beepersSupported: boolean
      |- clockSupport: boolean
      |- daAppPackageFormat[]: array
      |  `- item: string
      |- daAppsSupported: boolean
      |- daLanguageBindings[]: array
      |  `- item: string
      |- directionalitySupported: boolean
      |- endpointTypesSupported[]: array
      |  `- item: object
      |     |- SSLSupported: boolean
      |     |- authenticationTypesSupported[]: array
      |     |  `- item: string
      |     |- batchingSupported: boolean
      |     |- dataOnly: boolean
      |     |- retentionSupported: boolean
      |     `- type: string
      |- externalSerialPort[]: array
      |  `- item: string,enum=USER|DEBUG|NONE
      |- keypadSupport[]: array
      |  `- item: string
      |- llrpSupported: boolean
      |- maxAppLEDs: number
      |- maxDataEndpoints: number
      |- maxNumOperationsInAccessSequence: number
      |- maxNumPreFilters: number
      |- messageFormatsSupported[]: array
      |  `- item: string
      |- networkInterfaces[]: array
      |  `- item: object
      |     |- type: string,enum=ETHERNET|WIFI|BLUETOOTH|WAN
      |     |- internal: boolean
      |     |- ipStack[]: array
      |     |  `- item: string,enum=IPv4|IPv6
      |     |- ipAssignment[]: array
      |     |  `- item: string,enum=STATIC|DHCP
      |     |- 802.1x: boolean
      |     |- supportedSim[]: array
      |     |  `- item: string,enum=Physical SIM|Embedded SIM
      |     `- NetworkType[]: array
      |        `- item: string,enum=AUTO|LTE|NR5G
      |- numGPIs: number
      |- numGPOs: number
      |- restAPISupported: boolean
      |- rssiFilterSupported: boolean
      |- supportedDisplayType[]: array
      |  `- item: string,enum=NONE|LCD|HDMI
      |- supportedPowerSource[]: array
      |  `- item: string,enum=DC|POE|POE+|POWERBRICK|BATTERY
      |- supportedTagDataFormat[]: array
      |  `- item: string
      |- tagLocationingSupported: boolean
      `- triggers[]: array
         `- item: string
```
