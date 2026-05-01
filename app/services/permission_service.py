permissions = {
    "admin": ["add_device", "delete_device", "control_device", "view_sensor", "view_log"],
    "owner": ["add_device", "control_device", "view_sensor", "view_log"],
    "member": ["control_device", "view_sensor"],
    "guest": ["view_sensor"]
}

def check_permission(role, action):
    return action in permissions.get(role, [])