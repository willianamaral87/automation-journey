from helpers import read_yaml


def print_all_infos(info):
    print(info)


def print_only_vlans(vlans):
    print(f"Only vlans: {vlans}")

    for vlan in vlans:
        print(f"  - VLAN ID: {vlan['id']} - Name: {vlan['name']}")


def print_ospf_information(ospfarea):
    print(f"Full information: {ospfarea}")
  
    for o in ospfarea:
        print(
            f" --->> Area: {o['area']}"
            f" - Network: {o['network']}"
            f" - wildcard_mask: {o['wildcard_mask']}"
            )


def main():
    print("Main is working.")

    data = read_yaml("task018.yml")

    vlans = data['vlans']
    ospf_area = data['ospf']['areas']
    
    #print_all_infos(data)

    print('-------- VLANS --------')
    print_only_vlans(vlans)

    print('-------- OSPF --------')
    print_ospf_information(ospf_area)


if __name__ == "__main__":
    main()