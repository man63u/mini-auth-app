from datetime import datetime, timedelta, timezone


TOKEN_EXPIRE_MINUTES = 60 * 24 * 7


def create_token(user_id: str) -> dict:
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    return {
        "user_id": user_id,
        "expires_at": expires_at.isoformat()
    }


def is_token_expired(token: dict) -> bool:
    expires_at = datetime.fromisoformat(token["expires_at"])
    return datetime.now(timezone.utc) > expires_at