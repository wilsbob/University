import hashlib
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from jwt.exceptions import PyJWTError

from app.core.config import settings


def _password_digest(password: str) -> str:
    """SHA-256 hex digest so bcrypt never receives more than 72 bytes."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def hash_password(password: str) -> str:
    digest_bytes = _password_digest(password).encode("ascii")
    return bcrypt.hashpw(digest_bytes, bcrypt.gensalt()).decode("ascii")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    stored = hashed_password.encode("ascii")
    try:
        if bcrypt.checkpw(_password_digest(plain_password).encode("ascii"), stored):
            return True
    except ValueError:
        pass
    try:
        return bcrypt.checkpw(plain_password.encode("utf-8"), stored)
    except ValueError:
        return False


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.JWT_EXPIRE_MINUTES)
    to_encode["exp"] = int(expire.timestamp())
    return jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )


def decode_token(token: str) -> dict | None:
    try:
        return jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
        )
    except PyJWTError:
        return None
