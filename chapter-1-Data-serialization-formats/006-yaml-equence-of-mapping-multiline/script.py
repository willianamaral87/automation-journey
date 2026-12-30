from helpers import read_yaml


def print_all_info(data):
    print(data)
    print(type(data))


def print_device_info(data):
    #print(data)

    for each_device in data:
        #print(each_device)

        print(
            f"Hostname: {each_device['hostname']}" 
            f" - IP Address: {each_device['ip_address']}"
            #f" - MOTD: {each_device['motd'][0:12]}"
            )

        print(
            #f"Hostname: {each_device['hostname']}" 
            #f" - IP Address: {each_device['ip_address']}"
            f"MOTD: {each_device['motd']}"
            )


def main():
    print("Main is working...")

    data = read_yaml("sequence-of-mapping-multiline.yaml")

    #print_all_info(data)
    print_device_info(data)


if __name__ == "__main__":
    main()