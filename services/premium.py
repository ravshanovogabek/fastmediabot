import json
import os
from datetime import datetime, timedelta

PREMIUM_FILE = "premium.json"


def load_premium():
    if not os.path.exists(PREMIUM_FILE):
        return {}
    with open(PREMIUM_FILE, "r") as f:
        return json.load(f)


def save_premium(data):
    with open(PREMIUM_FILE, "w") as f:
        json.dump(data, f, indent=4)


def add_premium(user_id: int, days: int):
    data = load_premium()
    expire_date = datetime.now() + timedelta(days=days)
    data[str(user_id)] = expire_date.strftime("%Y-%m-%d %H:%M:%S")
    save_premium(data)


def is_premium(user_id: int):
    data = load_premium()

    if str(user_id) not in data:
        return False

    expire_date = datetime.strptime(data[str(user_id)], "%Y-%m-%d %H:%M:%S")

    if datetime.now() > expire_date:
        del data[str(user_id)]
        save_premium(data)
        return False

    return True