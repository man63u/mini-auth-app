from src.user_service import verify_user
from src.token_service import create_token


def login(username: str, password: str) -> dict:
    user_id = verify_user(username, password)

    if user_id is None:
        return {
            "ok": False,
            "error": "invalid credentials"
        }

    token = create_token(user_id)

    return {
        "ok": True,
        "token": token
    }