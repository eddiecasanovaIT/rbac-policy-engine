import json
import os

def load_policy(path="data/policy.json"):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Policy file not found: {path}")
    
    with open(path, "r") as f:
        policy = json.load(f)

    required_keys = {"roles", "users", "resources"}
    missing = required_keys - policy.keys()
    if missing:
        raise ValueError(f"Policy file missing required keys: {missing}")

    return policy