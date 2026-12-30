import json
import yaml

def read_json(path):
    # Use UTF-8 so the file is read the same way on every system.
    with open(path, "r", encoding="utf-8") as f:
        # json.load() parses the JSON text and converts it to Python objects.
        # A JSON array [ ] becomes a Python list (for example, a list of dictionaries).
        # A JSON object { } becomes a Python dict.
        return json.load(f)

def read_yaml(path):
    # Open the YAML file in read mode
    with open(path, "r") as file:
        # Read the YAML content and convert it into Python objects
        # Parse the YAML content and convert it into native Python objects
        # Parse the YAML file, interpret its structure, and convert its content into native Python objects (list, dict, str, int, etc.).
        return yaml.safe_load(file)