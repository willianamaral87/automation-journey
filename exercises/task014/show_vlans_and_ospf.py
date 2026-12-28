# Import the read_json function from the helpers.py file in this folder
from helpers import read_json


# Print the VLANs
def print_vlans(vlans):
    print("VLANs...")

    # Loop through each VLAN dictionary and print its id and name
    for vlan in vlans:
        print(f"   ID: {vlan['id']} - Name: {vlan['name']}")


# Print the section OSPF Area
def print_ospf_areas(ospf_areas):
    print("OSPF Areas...")

    # Loop through each OSPF area and print its area number, network, and wildcard mask
    for area in ospf_areas:
        #print(area)  # Debug line: shows the whole dictionary for each area
        print(f"   Area: {area['area']} - Network: {area['network']} - Wildcard : {area['wildcard_mask']}")


def main():
    # Read task014.json and convert it into a Python dictionary
    dic = read_json("task014.json")

    # Get the list of VLANs from the "vlans" key
    vlans = dic['vlans']

    # Get the list of OSPF areas from the "areas" list inside the "ospf" dictionary
    ospf_areas = dic['ospf']['areas']

    # Show the VLANs and OSPF areas
    print_vlans(vlans)
    print_ospf_areas(ospf_areas)


# Run main() only when this file is executed directly, not when it is imported
if __name__ == "__main__":
    main()