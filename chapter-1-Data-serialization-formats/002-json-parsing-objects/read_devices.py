# Imports the json module — built-in Python library 
# that handles JSON data (no pip install needed).
import json

# Load the JSON file
# Opens the file in read mode ("r")
# with → automatically closes the file when done (even if an error occurs)
# as f → gives the file object the name f to use inside the block
with open("device-object.json", "r") as f:
    # Reads the file f and converts the JSON into a Python object
    # Since the JSON starts with [ ], Python converts it to a list of dictionaries
    # If the JSON started with { }, Python would convert it to a single dictionary
    # json.load(f) is the parser — it reads the JSON text and converts to Python.
    device = json.load(f)


# Access each key directly — no index needed (single dict, not a list)
print(device['hostname'])
print(device['ip_address'])
print(device['type'])
print(device['model'])
print(device['location'])

# Check if there is interface on the list
print("Interfaces: ")
interfaces = device['interfaces']
if interfaces:
    for intf in interfaces: 
        print(f"   - {intf}")
else:
    print("   - There is no interface on the list!")
    

vlans = device['vlans']

print("VLANs: ")
if vlans:
    for vlan in vlans:
        print(f"   - VLAN {vlan}")
else:
    print("   - There is no VLAN on the list!")
    
print(device['status'])


