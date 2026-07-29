# GET /cloud/readerCapabilities RESPONSE — FX9600 (full tree)

```text
`- body: object
   `- capabilities: object
      |- antennas[]: array
      |  `- item: object
      |     |- port: integer
      |     `- type: string,enum=INTERNAL|EXTERNAL
      |- apiSupported: object
      |  `- versions: object
      |     |- documentation: string
      |     `- version: string,enum=v1
      |- appLedColors[]: array
      |  `- item: string,enum=RED|GREEN|AMBER
      |- asyncManagementEventsSupported: boolean
      |- beepersSupported: boolean
      |- clockSupport: boolean
      |- daAppPackageFormat[]: array
      |  `- item: string,enum=DEBIAN
      |- daAppsSupported: boolean
      |- daLanguageBindings[]: array
      |  `- item: string,enum=PYTHON|NODEJS
      |- directionalitySupported: boolean
      |- endpointTypesSupported[]: array
      |  `- item: object
      |     |- SSLSupported: boolean
      |     |- authenticationTypesSupported[]: array
      |     |  `- item: string,enum=MTLS|TLS|BASIC|DIGEST|DIGEST_IE|NTLM|ONLY|NTLM_WB|ANY|ANYSAFE
      |     |- batchingSupported: boolean
      |     |- dataOnly: boolean
      |     |- retentionSupported: boolean
      |     `- type: string,enum=MQTT|MQTT_WS|TCPIP|WEBSOCKET|AWS_IOT_CORE|HTTP|AZURE_IOT_HUB
      |- externalSerialPort[]: array
      |  `- item: string,enum=NONE|USER|DEBUG
      |- keypadSupport[]: array
      |  `- item: string,enum=NONE|28-KEY
      |- llrpSupported: boolean
      |- maxAppLEDs: integer
      |- maxDataEndpoints: integer
      |- maxNumOperationsInAccessSequence: integer
      |- maxNumPreFilters: integer
      |- messageFormatsSupported[]: array
      |  `- item: string,enum=JSON
      |- networkInterfaces[]: array
      |  `- item: object
      |     |- 802.1x: boolean
      |     |- internal: boolean
      |     |- ipAssignment[]: array
      |     |  `- item: string,enum=STATIC|DHCP
      |     |- ipStack[]: array
      |     |  `- item: string,enum=IPv4|IPv6
      |     `- type: string,enum=ETHERNET|WIFI|BLUETOOTH
      |- numGPIs: integer
      |- numGPOs: integer
      |- restAPISupported: boolean
      |- rssiFilterSupported: boolean
      |- supportedDisplayType[]: array
      |  `- item: string,enum=NONE|LCD
      |- supportedPowerSource[]: array
      |  `- item: string,enum=DC|POE|POE+|BATTERY
      |- supportedTagDataFormat[]: array
      |  `- item: string,enum=GS1|HEX
      |- tagLocationingSupported: boolean
      `- triggers[]: array
         `- item: string,enum=GPI|HANDHELD
```
