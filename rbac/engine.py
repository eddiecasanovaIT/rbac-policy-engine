import datetime
import os

LOG_FILE = "logs/access.log"

def _log(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {message}"
    print(entry)
    os.makedirs("logs", exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(entry + "\n")

def get_user_permissions(policy, username):
    user_roles = policy["users"].get(username, [])
    permissions = set()
    for role in user_roles:
        role_perms = policy["roles"].get(role, [])
        permissions.update(role_perms)
    return permissions, user_roles

def check_resource_access(policy, username, resource):
    allowed_roles = policy["resources"].get(resource, [])
    user_roles = policy["users"].get(username, [])
    return any(role in allowed_roles for role in user_roles)

def evaluate_access(policy, username, action, resource):
    if username not in policy["users"]:
        _log(f"DENY | user='{username}' action='{action}' resource='{resource}' reason='User not found'")
        return False

    if resource not in policy["resources"]:
        _log(f"DENY | user='{username}' action='{action}' resource='{resource}' reason='Resource not found'")
        return False

    permissions, user_roles = get_user_permissions(policy, username)
    has_permission = action in permissions
    has_resource_access = check_resource_access(policy, username, resource)

    if has_permission and has_resource_access:
        _log(f"ALLOW | user='{username}' roles={user_roles} action='{action}' resource='{resource}'")
        return True
    elif not has_permission:
        _log(f"DENY | user='{username}' roles={user_roles} action='{action}' resource='{resource}' reason='Permission not granted by role'")
    else:
        _log(f"DENY | user='{username}' roles={user_roles} action='{action}' resource='{resource}' reason='Role not authorized for this resource'")
    
    return False