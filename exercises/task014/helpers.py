import json

def read_json(path):
    # Use UTF-8 so the file is read the same way on every system.
    with open(path, "r", encoding="utf-8") as f:
        # json.load() parses the JSON text and converts it to Python objects.
        # A JSON array [ ] becomes a Python list (for example, a list of dictionaries).
        # A JSON object { } becomes a Python dict.
        return json.load(f)