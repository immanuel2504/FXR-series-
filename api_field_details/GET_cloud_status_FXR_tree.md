# GET /cloud/status RESPONSE — FXR 60/90 (full tree)

```text
`- body: object
   |- antennas: object
   |  |- 1: string,enum=connected|disconnected
   |  |- 2: string,enum=connected|disconnected
   |  |- 3: string,enum=connected|disconnected
   |  |- 4: string,enum=connected|disconnected
   |  |- 5: string,enum=connected|disconnected
   |  |- 6: string,enum=connected|disconnected
   |  |- 7: string,enum=connected|disconnected
   |  `- 8: string,enum=connected|disconnected
   |- ble: object
   |  |- beaconCounts: object
   |  |  |- altBeacon: integer
   |  |  |- eddystone: integer
   |  |  |- generic: integer
   |  |  |- iBeacon: integer
   |  |  `- total: integer
   |  |- scanStartTime: string
   |  `- scanState: string,enum=running|stopped
   |- cpu: object
   |  |- system: number
   |  `- user: number
   |- flash: object
   |  |- platform: object
   |  |  |- free: number
   |  |  |- total: number
   |  |  `- used: number
   |  |- readerConfig: object
   |  |  |- free: number
   |  |  |- total: number
   |  |  `- used: number
   |  |- readerData: object
   |  |  |- free: number
   |  |  |- total: number
   |  |  `- used: number
   |  `- rootFileSystem: object
   |     |- free: number
   |     |- total: number
   |     `- used: number
   |- impinjGen2X: object
   |  |- active: boolean
   |  `- feature: string,enum=fastId|tagFocus|tagProtect|tagQuieting
   |- interfaceConnectionStatus: object
   |  `- data[]: array
   |     `- item: object
   |        |- connectionError: string
   |        |- connectionStatus: string
   |        |- description: string
   |        `- interface: string
   |- ntp: object
   |  |- offset: number
   |  `- reach: number
   |- powerNegotiation: string
   |- powerSource: string,enum=DC|POE|POE+
   |- radioActivity: string,enum=active|inactive
   |- radioConnection: string,enum=connected|disconnected
   |- ram: object
   |  |- free: number
   |  |- total: number
   |  `- used: number
   |- systemTime: string
   |- temperature: number
   `- uptime: string
```
