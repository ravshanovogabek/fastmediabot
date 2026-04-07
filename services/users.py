import json
import os
from datetime import datetime, timedelta

USERS_FILE = "users.json"

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(data):
    with open(USERS_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_user(user_id: int):
    data = load_users()
    if str(user_id) not in data:
        data[str(user_id)] = {"premium": None, "banned": False}
        save_users(data)

def ban_user(user_id: int):
    data = load_users()
    if str(user_id) in data:
        data[str(user_id)]["banned"] = True
        save_users(data)

def unban_user(user_id: int):
    data = load_users()
    if str(user_id) in data:
        data[str(user_id)]["banned"] = False
        save_users(data)

def get_banned(user_id: int) -> bool:
    data = load_users()
    return data.get(str(user_id), {}).get("banned", False)

def set_premium(user_id: int, days: int):
    data = load_users()
    expire = datetime.now() + timedelta(days=days)
    if str(user_id) not in data:
        data[str(user_id)] = {"premium": None, "banned": False}
    data[str(user_id)]["premium"] = expire.strftime("%Y-%m-%d %H:%M:%S")
    save_users(data)

def is_premium(user_id: int) -> bool:
    data = load_users()
    user = data.get(str(user_id))
    if not user or not user.get("premium"):
        return False
    expire = datetime.strptime(user["premium"], "%Y-%m-%d %H:%M:%S")
    if datetime.now() > expire:
        user["premium"] = None
        save_users(data)
        return False
    return True

def get_all_users():
    return load_users()