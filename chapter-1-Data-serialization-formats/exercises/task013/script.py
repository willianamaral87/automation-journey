
from helpers import read_json


def print_devices(devices_list):
    for device in devices_list:
        print(f" {device['interface_name']} - {device['ip_address']}/{device['subnet_mask']} - {device['description']}")


def main():
    # Print a message to show that main() started
    print('Main function')

    devices_list = read_json("task013.json")
    print(f"The devices_list is : {type(devices_list)}")

    print_devices(devices_list)


if __name__ == "__main__":
    main()