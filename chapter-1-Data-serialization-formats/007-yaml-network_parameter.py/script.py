from helpers import read_yaml
from pprint import pprint

import json


def print_info_using_json_dumps(data):
    # json.dumps() → serialization: converts Python dict to JSON string
    # json.dump()  → Python → arquivo JSON
    # indent=3     → formats the output with 3 spaces of indentation (human-readable)
    # "s" in dumps → returns a string (json.dump() writes to a file)
    print("Printing using JSON DUMPS: ... ")
    print(json.dumps(data, indent=3))


def print_info_using_pprint(data):
    # pprint → pretty print: formats Python objects in a readable way
    print("Printing using PPRINT: ... ")
    pprint(data)



def main():
    print("Main is working...")

    network_data = read_yaml("network_parameter.yaml")

    print_info_using_json_dumps(network_data)

    print()


    print_info_using_pprint(network_data)


if __name__ == "__main__":
    main()