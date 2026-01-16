import json, os

PATH = "data/processed/latest_signal.json"

def read_latest_signal():
    if not os.path.exists(PATH):
        return {"error": "Signal not yet generated"}
    with open(PATH) as f:
        return json.load(f)
