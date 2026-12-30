from helpers import read_yaml


def print_as_list(data_devices):
    print(data_devices)
    print(type(data_devices))


def print_device_infos(data_devices):
    for device in data_devices:
        print(
            f"Interface: {device['interface_name']} - "
            f"IP Address: {device['ip_address']} - "
            f"Mask: {device['subnet_mask']} - "
            f"Description: {device['description']}"
        )


def main():
    print("Main is working....")

    data = read_yaml("task017.yml")

    #print_as_list(data)

    print_device_infos(data)


if __name__ == "__main__":
    main()