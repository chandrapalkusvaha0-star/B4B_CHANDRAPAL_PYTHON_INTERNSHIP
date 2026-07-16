admin_perms = {"create", "read", "update", "delete", "manage_users"}
editor_perms = {"create", "read", "update"}

user_perms = editor_perms # this user is an editor
required_perm = "delete"

# Check if user's permissions are a superset of required admin permission
can_do = required_perm in user_perms # or admin_perms.issubset(user_perms) for all admin perms

if can_do:
    print("Allowed: User can perform admin action")
else:
    print("Denied: User does not have admin permissions")