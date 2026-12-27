###########################################################################
###################### Notes — devices-object.json ########################
###########################################################################

The file contains 1 JSON object (dict in Python).
No array wrapping it — just a single device.

Structure:
{ }        → object/dict  → one device (SW-CORE-01)

Keys:
  hostname    → string   → "SW-CORE-01"
  ip_address  → string   → "192.168.1.1"
  type        → string   → "switch"
  model       → string   → "Cisco Catalyst 9300"
  location    → string   → "Data Center - Rack A1"
  interfaces  → array    → list of interface names (strings)
  vlans       → array    → list of VLAN IDs (integers)
  status      → string   → "online"

Access in Python:
  device["hostname"]        → "SW-CORE-01"
  device["interfaces"][0]   → "GigabitEthernet1/0/1"
  device["vlans"]           → [10, 20, 30, 99]

Difference from devices-list-object.json:
  devices-object.json       → { }   → dict   → 1 device
  devices-list-object.json  → [ ]   → list   → 4 devices


###########################################################################
################### Notes — devices-list-object.json ######################
###########################################################################

The file contains 1 JSON array (list in Python).
Inside the array, there are 4 JSON objects (dict in Python).

Structure:
[ ]        → array/list   → holds the 4 devices
  { }      → object/dict  → one device (SW-CORE-01)
  { }      → object/dict  → one device (SW-ACCESS-01)
  { }      → object/dict  → one device (RTR-EDGE-01)
  { }      → object/dict  → one device (FW-EDGE-01)

Each object has these keys:
  hostname    → string   → "SW-CORE-01"
  ip_address  → string   → "192.168.1.1"
  type        → string   → "switch" / "router" / "firewall"
  model       → string   → "Cisco Catalyst 9300"
  location    → string   → "Data Center - Rack A1"
  interfaces  → array    → list of interface names (strings)
  vlans       → array    → list of VLAN IDs (integers), can be empty []
  status      → string   → "online" / "offline"

Notes:
  - interfaces and vlans are nested arrays inside each object
  - vlans: [] means no VLANs assigned (router and firewall)
  - json.load() converts the file → Python list of dicts