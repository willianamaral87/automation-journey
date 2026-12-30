from helpers import read_yaml

data = read_yaml("task016.yml")

print(data)
print(type(data))

print('\n------\n')

print(data['ip_address'])
print(data['subnet_mask'])
print(data['mtu'])
