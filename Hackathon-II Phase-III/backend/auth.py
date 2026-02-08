from fastapi import Depends, HTTPException, Header
from typing import Dict, Optional
import jwt
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_current_user(authorization: str = Header(None)) -> Dict[str, str]:
    """
    Extract and verify JWT token from Authorization header.

    Args:
        authorization: Authorization header value

    Returns:
        Dictionary with user_id and email from token payload

    Raises:
        HTTPException: If token is missing, invalid, or expired
    """
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid authorization header")

    token = authorization.replace("Bearer ", "")

    try:
        payload = jwt.decode(
            token,
            os.getenv("BETTER_AUTH_SECRET"),
            algorithms=["HS256"]
        )
        user_id = payload.get("sub")  # Better Auth uses "sub" for user ID
        email = payload.get("email")

        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token payload")

        return {"user_id": user_id, "email": email}

    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")


def verify_user_ownership(token_user_id: str, url_user_id: str):
    """
    Verify that the user_id from the JWT token matches the user_id in the URL.

    Args:
        token_user_id: User ID extracted from JWT token
        url_user_id: User ID from the URL parameter

    Raises:
        HTTPException: If user IDs don't match (403 Forbidden)
    """
    if token_user_id != url_user_id:
        raise HTTPException(
            status_code=403,
            detail="You can only access your own resources"
        )