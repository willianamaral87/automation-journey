from helpers import read_yaml

data = read_yaml("task015.yaml")

print(data)
print(type(data))


print('\n------\n')

for level in data:
    print(level)