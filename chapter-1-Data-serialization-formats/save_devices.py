import json

# Python list of dictionaries — each dictionary represents a network device
devices = [
    {
        "hostname": "SW-CORE-01",
        "ip_address": "192.168.1.1",
        "type": "switch",
        "model": "Cisco Catalyst 9300",
        "location": "Data Center - Rack A1",
        "interfaces": [
            "GigabitEthernet1/0/1",
            "GigabitEthernet1/0/2",
            "GigabitEthernet1/0/3"
        ],
        "vlans": [10, 20, 30, 99],
        "status": "online"
    },
    {
        "hostname": "SW-ACCESS-01",
        "ip_address": "192.168.1.2",
        "type": "switch",
        "model": "Cisco Catalyst 2960",
        "location": "Floor 1 - Rack B2",
        "interfaces": [
            "FastEthernet0/1",
            "FastEthernet0/2",
            "GigabitEthernet0/1"
        ],
        "vlans": [10, 20],
        "status": "online"
    }
]

# Save the content of list devices to the file devices-serialization.json
# Serialization: convert Python list → JSON file
# "w" = write mode — creates the file if it doesn't exist, overwrites if it does
with open("devices-serialization.json", "w") as f:
    # devices     : Python list
    # f           : file to write to
    # indent      : number of spaces for indentation (makes JSON human-readable)
    # json.dump() : Serialization — converts Python object to JSON text and writes to file
    json.dump(devices, f, indent=4)

print("File saved!")
