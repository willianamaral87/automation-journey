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


print(type(device))
print(device)
print('xxxxxxxxxxxxxxxx')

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















'''
print(f"Total devices: {len(devices)}\n")
print("=" * 50)

# Loop through all devices
for device in devices:
    print(f"Hostname  : {device['hostname']}")
    print(f"IP Address: {device['ip_address']}")
    print(f"Type      : {device['type']}")
    print(f"Model     : {device['model']}")
    print(f"Location  : {device['location']}")
    print(f"Status    : {device['status'].upper()}")
    
    
    # Rule: ', '.join(list) → converts list to string with ","  between each item.
    # Takes the list → ["Gi1/0/1", "Gi1/0/2", "Gi1/0/3"]
    # Joins into a string separated by ,  → "Gi1/0/1, Gi1/0/2, Gi1/0/3"
    print(f"Interfaces: {', '.join(device['interfaces'])}")

    # If the device has VLANs (list is not empty), print them
    if device['vlans']:
        print(f"VLANs     : {device['vlans']}")
    else:
        print(f"VLANs     : N/A")

    print("=" * 50)

# Filter: show only offline devices using list comprehension
# If the list is not empty, print each offline device
# If the list is empty, all devices are online
print("\n--- OFFLINE DEVICES ---")
offline = [d for d in devices if d['status'] == 'offline']
if offline:
    for d in offline:
        print(f"  {d['hostname']} {d['ip_address']}")
else:
    print("  All devices are online.")


# Filter: show only switches using list comprehension
# Prints hostname and VLANs for each switch
print("\n--- SWITCHES ---")
switches = [d for d in devices if d['type'] == 'switch']
for s in switches:
    print(f"  {s['hostname']} - VLANs: {s['vlans']}")


# Filter: show only firewalls using list comprehension
# Iterates over each fw in devices, adds fw to the list if type == "firewall"
print("\n--- FIREWALLS ---")

firewall = [ fw for fw in devices if fw['type'] == "firewall" ]

for fw in firewall:
    print(f"  {fw['hostname']} - {fw['ip_address']}")


# Filter: show only routers using list comprehension
# If the list is not empty, print each router's hostname and IP
# If the list is empty, print a message
print("\n--- ROUTERS ---")

routers = [ r for r in devices if r['type'] == "router" ]

if routers:
    for r in routers:
        print(f"  {r['hostname']} - {r['ip_address']}")
else:
    print("  No routers on the list!")

'''