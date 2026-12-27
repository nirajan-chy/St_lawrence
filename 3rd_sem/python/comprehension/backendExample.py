users = [
    {"name": "Ram", "active": True},
    {"name": "Sita", "active": False},
    {"name": "Hari", "active": True}
]

active_users = [
    user["name"]
    for user in users
    if user["active"]
]

print(active_users) # ['Ram', 'Hari']