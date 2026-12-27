import json

# Load the JSON file
with open("devices.json", "r") as f:
    devices = json.load(f)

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
    print(f"Interfaces: {', '.join(device['interfaces'])}")

    if device['vlans']:
        print(f"VLANs     : {device['vlans']}")
    else:
        print(f"VLANs     : N/A")

    print("=" * 50)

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
