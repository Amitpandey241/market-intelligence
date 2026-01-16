import numpy as np, json, os
from datetime import datetime

os.makedirs("data/processed", exist_ok=True)
PATH = "data/processed/latest_signal.json"

def generate_signal(vectors):
    scores = np.asarray(vectors.mean(axis=1)).flatten()
    data = {
        "instrument": "NIFTY50",
        "signal": float(scores.mean()),
        "confidence": float(scores.std()),
        "timestamp": datetime.utcnow().isoformat()
    }
    with open(PATH, "w") as f:
        json.dump(data, f)
    return data
