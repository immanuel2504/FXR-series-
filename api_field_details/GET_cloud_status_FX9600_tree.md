# GET /cloud/status RESPONSE — FX9600 (full tree)

```text
`- body: object
   |- antennas: object
   |  |- 0: string,enum=connected|disconnected|unknown
   |  |- 1: string,enum=connected|disconnected|unknown
   |  |- 2: string,enum=connected|disconnected|unknown
   |  |- 3: string,enum=connected|disconnected|unknown
   |  |- 4: string,enum=connected|disconnected|unknown
   |  |- 5: string,enum=connected|disconnected|unknown
   |  |- 6: string,enum=connected|disconnected|unknown
   |  |- 7: string,enum=connected|disconnected|unknown
   |  |- 8: string,enum=connected|disconnected|unknown
   |  |- 9: string,enum=connected|disconnected|unknown
   |  |- 10: string,enum=connected|disconnected|unknown
   |  |- 11: string,enum=connected|disconnected|unknown
   |  |- 12: string,enum=connected|disconnected|unknown
   |  `- 13: string,enum=connected|disconnected|unknown
   |- cpu: object
   |  |- system: integer
   |  `- user: integer
   |- flash: object
   |  |- platform: object
   |  |  |- free: integer
   |  |  |- total: integer
   |  |  `- used: integer
   |  |- readerConfig: object
   |  |  |- free: integer
   |  |  |- total: integer
   |  |  `- used: integer
   |  |- readerData: object
   |  |  |- free: integer
   |  |  |- total: integer
   |  |  `- used: integer
   |  `- rootFileSystem: object
   |     |- free: integer
   |     |- total: integer
   |     `- used: integer
   |- imageDownloadProgress: number
   |- interfaceConnectionStatus: object
   |  `- data[]: array
   |     `- item: object
   |        |- connectionError: string
   |        |- connectionStatus: string,enum=Connected|disconnected
   |        |- description: string
   |        `- interface: string
   |- ntp: oneOf
   |  |- oneOf#0: object
   |  |  |- offset: number
   |  |  `- reach: integer
   |  `- oneOf#1: string,enum=NOT_CONFIGURED
   |- overallUpdateProgress: number
   |- powerNegotiation: string,enum=DISABLED|NOTAPPLICABLE|ONGOING|FAILURE|SUCCEEDED
   |- powerSource: string,enum=DC|POE|POE+
   |- radioActivitiy: string,enum=active|inactive|unknown
   |- radioConnection: string,enum=connected|disconnected
   |- ram: object
   |  |- free: integer
   |  |- total: integer
   |  `- used: integer
   |- status: string,enum=rebooting
   |- systemTime: string
   |- temperature: integer
   |- updateProgressDetails: object
   |  |- applications: number
   |  |- os: number
   |  |- platform: number
   |  |- radioFirmware: number
   |  `- rootFileSystem: number
   `- uptime: string
```
