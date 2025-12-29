import json

def load_config():
    with open("config.json", "r") as config_file:
        config_data = config_file.read()

    config = json.loads(config_data)

    return config