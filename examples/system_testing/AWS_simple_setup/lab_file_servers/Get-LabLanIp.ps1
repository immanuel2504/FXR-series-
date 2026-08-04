# Shared helper: pick a usable LAN IPv4 for reader download URLs.
function Get-LabLanIp {
    $addrs = Get-NetIPAddress -AddressFamily IPv4 -ErrorAction SilentlyContinue |
        Where-Object {
            $_.IPAddress -notlike "127.*" -and
            $_.IPAddress -notlike "169.254.*" -and
            $_.PrefixOrigin -ne "WellKnown"
        }

    $preferred = $addrs | Where-Object {
        $_.InterfaceAlias -match 'Wi-?Fi|Ethernet|LAN'
    } | Select-Object -First 1 -ExpandProperty IPAddress

    if ($preferred) { return $preferred }

    $any = $addrs | Select-Object -First 1 -ExpandProperty IPAddress
    if ($any) { return $any }

    return $null
}
