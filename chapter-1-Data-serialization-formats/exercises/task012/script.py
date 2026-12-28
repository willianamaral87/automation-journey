
from helpers import read_json


def print_full_device_info(device):
    print(f"Full information: {device}")


def print_device_info(device):
    print(f"ip_address: {device['ip_address']} - Subnet Mask: {device['subnet_mask']} - MTU: {device['mtu']}")


def main():
    # read JSON File
    device = read_json("task012.json")

    print_full_device_info(device)

    # Show devices info
    print_device_info(device)


# Run main() only when this file is executed directly, not when it is imported
if __name__ == "__main__":
    main()
