import re
import json
from datetime import datetime

def validate_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 10


def save_candidate(data):
    try:
        with open("data/candidates.json", "r") as f:
            candidates = json.load(f)
    except:
        candidates = []

    data["timestamp"] = str(datetime.now())
    candidates.append(data)

    with open("data/candidates.json", "w") as f:
        json.dump(candidates, f, indent=4)