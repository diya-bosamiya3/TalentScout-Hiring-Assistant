import re
import json
import os
from datetime import datetime

def validate_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 10


def save_candidate(data):
    file_path = "data/candidates.json"

    # ✅ Ensure folder exists
    os.makedirs("data", exist_ok=True)

    # ✅ Load existing data safely
    if os.path.exists(file_path):
        try:
            with open(file_path, "r") as f:
                candidates = json.load(f)
        except json.JSONDecodeError:
            candidates = []
    else:
        candidates = []

    # ✅ Add timestamp
    data["timestamp"] = str(datetime.now())

    # ✅ Append new data
    candidates.append(data)

    # ✅ Save back
    with open(file_path, "w") as f:
        json.dump(candidates, f, indent=4)