import sqlite3
import html
import logging


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

permissions = {
    "admin": [
        "view_sensors",
        "update_sensors",
        "register_sensor",
        "delete_farm",
        "manage_users"
    ],
    "farm_worker": [
        "view_sensors",
        "update_sensors",
        "register_sensor"
    ],
    "viewer": [
        "view_sensors"
    ]
}

farms = {
    101: {"name": "Green Farm", "owner_id": 2},
    102: {"name": "Blue Farm", "owner_id": 3}
}

def check_farm_access(user_email, farm_id):
    user = find_user(user_email)
    farm = farms.get(farm_id)

    if user is None:
        logging.info("User does not exist")
        return 401
    elif user is not None:
            if farm is None:
                logging.info("Farm does not exist")
                return 404
            elif farm is not None:
                if user[3] == "admin":
                    logging.info("User is an Admin")
                    return 200
                else:
                    logging.info("User not Admin")
            if farm.get("owner_id") == user[0]:
                logging.info("User owns farm")
                return 200
            else:
                logging.info("User not owner")
                return 403

def request_access(user_email, action):
     user = find_user(user_email)

     if user is not None:
          permissions_for_user = check_permission(user[3],action)
          if permissions_for_user:
             logging.info("Access granted")
             return 200
          else:
            logging.warning("Access denied")
            return 403
     else:
        logging.warning("Unknown user")
        return 401

def check_permission(role, action):
        permissions_for_role =permissions.get(role, [])

        return action in permissions_for_role
            
def find_user(email):
    cursor.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    )
    return cursor.fetchone()

def sanitize_input(user_input):
    return html.escape(user_input)

connection = sqlite3.connect(":memory:")
cursor = connection.cursor()
cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            role TEXT NOT NULL
        )
""")

connection.commit()
print("Database created successfully.")

users = [
    (1, "alice", "alice@farmly.example", "admin"),
    (2, "bob", "bob@farmly.example", "farm_worker"),
    (3, "charlie", "charlie@farmly.example", "viewer")
]

cursor.executemany("""
    INSERT INTO users (id, username, email, role)
    VALUES (?, ?, ?, ?)
""", users)

connection.commit()

cursor.execute("SELECT * FROM users")

for user in cursor.fetchall():
    print(user)


print(find_user("alice@farmly.example"))
print(find_user("unknown@farmly.example"))
print(find_user("O'Reilly"))

print(sanitize_input("Farmly Dashboard"))
print(sanitize_input("<h1>Welcome</h1>"))
print(sanitize_input("Fish & Plants"))

print(check_permission("admin", "delete_farm"))
print(check_permission("farm_worker", "update_sensors"))
print(check_permission("viewer", "delete_farm"))
print(check_permission("unknown", "view_sensors"))
print(check_permission("admin", "unknown_action"))

print(check_permission("unknown", "none"))
print(check_permission("unknown", "one"))
print(check_permission("unknown", ""))
print(check_permission("viewer", "view_sensors"))

print(request_access("alice@farmly.example", "delete_farm"))
print(request_access("bob@farmly.example", "delete_farm"))
print(request_access("charlie@farmly.example", "view_sensors"))
print(request_access("unknown@farmly.example", "view_sensors"))


print(check_farm_access("alice@farmly.example", 102))
print(check_farm_access("bob@farmly.example", 101))
print(check_farm_access("bob@farmly.example", 102))
print(check_farm_access("charlie@farmly.example", 102))
print(check_farm_access("bob@farmly.example", 999))
print(check_farm_access("unknown@farmly.example", 101))