USERS = {
    "alice": {
        "password": "password123",
        "id": "user_1"
    }
}


def verify_user(username: str, password: str) -> str | None:
    user = USERS.get(username)
    if not user:
        return None

    if user["password"] != password:
        return None

    return user["id"]