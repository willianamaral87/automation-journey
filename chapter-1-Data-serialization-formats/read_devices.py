# Imports the json module — built-in Python library 
# that handles JSON data (no pip install needed).
import json 

# Load the JSON file
# Opens the file in read mode ("r")
# with → automatically closes the file when done (even if an error occurs)
# as f → gives the file object the name f to use inside the block
with open("devices-list-object.json", "r") as f:
    # Reads the file f and converts the JSON into a Python object
    # Since the JSON starts with [ ], Python converts it to a list of dictionaries
    # If the JSON started with { }, Python would convert it to a single dictionary
    # json.load(f) is the parser — it reads the JSON text and converts to Python.
    devices = json.load(f) 

# Return the type of the devices variable to confirm it's a list
print(type(devices))  

print(f"Total devices: {len(devices)}\n")
print("=" * 50)

# print(devices[3])


print("X" * 50)

for device in devices:
    print(f"Hostname   : {device['hostname']} - IP Address : {device['ip_address']}")
  
    #print(f"Hostname : {device['hostname']} - IP : {device['ip_address']} - Type: {device['type']} - Model: {device['model']} - Location: {device['location']} - interfaces: {', '.join(device['interfaces'])} ")

    # Rule: ', '.join(list) → converts list to string with ,  between each item.
    # Takes the list → ["Gi1/0/1", "Gi1/0/2", "Gi1/0/3"]
    # Joins into a string separated by ,  → "Gi1/0/1, Gi1/0/2, Gi1/0/3"


    # If the device has VLANs (list is not empty), print them
  
  

    

    if device['vlans']:
        print(device['vlans'])
    else:
        print('No VLANs configured')



print('------- OFFLINE Devices -------')


for device in devices:
    if device['status'] == 'offline':
        print(f"{device['hostname']} - {device['ip_address']} - {device['status'].upper()}")


print('------- Only Switches -------')
for device in devices:
    if device['type'] == 'switch':
        print(f"{device['hostname']} - {device['ip_address']} - {device['type']} ")





print('*' * 100)






# Loop through all devices
for device in devices:
    print(f"Hostname  : {device['hostname']}")
    print(f"IP Address: {device['ip_address']}")
    print(f"Type      : {device['type']}")
    print(f"Model     : {device['model']}")
    print(f"Location  : {device['location']}")
    print(f"Status    : {device['status'].upper()}")
    print(f"Interfaces: {', '.join(device['interfaces'])}")

    if device['vlans']:
        print(f"VLANs     : {device['vlans']}")
    else:
        print(f"VLANs     : N/A")

    print("=" * 50)

"""    

"""
# Filter: show only offline devices
print("\n--- OFFLINE DEVICES ---")
offline = [d for d in devices if d['status'] == 'offline']
if offline:
    for d in offline:
        print(f"  {d['hostname']} ({d['ip_address']})")
else:
    print("  All devices are online.")

# Filter: show only switches
print("\n--- SWITCHES ---")
switches = [d for d in devices if d['type'] == 'switch']
for s in switches:
    print(f"  {s['hostname']} - VLANs: {s['vlans']}")


print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")


# List comprehension
#  [d(1)   for d(2) in devices   if d(2)['status'] == "offline"]
# Iterates over each d(2) in devices
# If d(2)['status'] == "offline" is True, d(1) is added to the new list
# If False, d(2) is skipped
devices_offline = [ d for d in devices if d['status'] == "offline"]



print(type(devices_offline))


print(devices_offline)

print('xxxx')

if devices_offline:
    for d in devices_offline:
        print(f"{d['hostname']} -  {d['status']} " )
else:
    print("The list is empty")



#print(f" {dispositivo['hostname']}")


print("--------- SWITCH AREA ---------")

 

for d in devices:
    #print(d['type'])

    if d['type'] == "switch":
        print(d['hostname'])


print("--------- List comprehension ---------")

switches = [ d for d in devices if d['type'] == "switch"]


for s in switches:
    print(f"{s['hostname']} - {s['ip_address']}")














print("--------- List comprehension - ROUTERS ---------")



routers = [ d for d in devices if d['type'] == 'router']

if routers:
    for r in routers:
        print(f"Hostname : {r['hostname']} - IP Address : {r['ip_address']}")


print("--------- List comprehension - Firewalls ---------")








firewalls = [ d for d in devices if d['type'] == 'firewall']

if firewalls:
    for fw in firewalls:
        print(f"Hostname: {fw['hostname']} - IP Address : {fw['ip_address']} ")







