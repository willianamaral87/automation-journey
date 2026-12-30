from helpers import read_yaml

def print_device_data(data_device):
    print(data_device['ip_address'])
    print(data_device['subnet_mask'])
    print(data_device['mtu'])


def main():
    print("Main is working..")

    data = read_yaml("task016.yml")

    #print(data)
    #print(type(data))

    print('\n------\n')

    print_device_data(data)

if __name__ == "__main__":
    main()