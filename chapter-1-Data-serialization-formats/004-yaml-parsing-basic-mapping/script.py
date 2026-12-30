from helpers import read_yaml

data = read_yaml("inventory.yaml")

print(data)
print(type(data))

print(data['Border-Router-1'])
print(data['Border-Router-2'])
print(data['Border-Router-3'])


print("---------------")
for k, v in data.items():
    print(k, " - ",v)