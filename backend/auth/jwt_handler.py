from datetime import datetime, timedelta
from jose import jwt, JWTError

from backend.config import (
    JWT_SECRET_KEY,
    JWT_ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES
)


# ==========================================================
# CREATE ACCESS TOKEN
# ==========================================================

def create_access_token(user_id: int, email: str) -> str:
    """
    Generate JWT token for a logged-in user.
    """

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "user_id": user_id,
        "email": email,
        "exp": expire
    }

    token = jwt.encode(
        payload,
        JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )

    return token


# ==========================================================
# VERIFY TOKEN
# ==========================================================

def verify_token(token: str):
    """
    Verify JWT token.

    Returns decoded payload if valid,
    otherwise returns None.
    """

    try:

        payload = jwt.decode(
            token,
            JWT_SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )

        return payload

    except JWTError:

        return None


# ==========================================================
# GET USER ID
# ==========================================================

def get_user_id(token: str):
    """
    Extract user ID from token.
    """

    payload = verify_token(token)

    if payload is None:
        return None

    return payload.get("user_id")


# ==========================================================
# GET EMAIL
# ==========================================================

def get_email(token: str):
    """
    Extract email from token.
    """

    payload = verify_token(token)

    if payload is None:
        return None

    return payload.get("email")


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("JWT Test")
    print("=" * 60)

    token = create_access_token(
        user_id=1,
        email="user@example.com"
    )

    print("\nGenerated Token:\n")
    print(token)

    print("\nDecoded Payload:\n")

    payload = verify_token(token)

    print(payload)

    print("\nUser ID :", get_user_id(token))

    print("Email   :", get_email(token))

    print("=" * 60)