import json

def load_config(file: str, model: str):
    try:
        with open(file, model) as archive:
            return json.load(archive)
    except FileNotFoundError:
        exit()

