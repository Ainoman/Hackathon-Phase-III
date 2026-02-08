from fastapi import HTTPException, Depends, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import os
from dotenv import load_dotenv
import uuid

# Load environment variables
load_dotenv()

# Initialize security scheme
security = HTTPBearer()

# Get JWT configuration from environment
JWT_PUBLIC_KEY = os.getenv("JWT_PUBLIC_KEY")
JWT_PRIVATE_KEY = os.getenv("JWT_PRIVATE_KEY", "fallback_secret_key_for_dev")  # For dev only
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
JWT_EXPIRATION = int(os.getenv("JWT_EXPIRATION", 604800))  # 7 days default

if not JWT_PUBLIC_KEY and JWT_ALGORITHM.startswith("RS"):
    # For development, we'll use HS256 with a fallback secret
    JWT_ALGORITHM = "HS256"
    JWT_PUBLIC_KEY = JWT_PRIVATE_KEY


def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a new JWT access token.

    Args:
        data: Dictionary containing the token payload
        expires_delta: Optional timedelta for token expiration

    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(seconds=JWT_EXPIRATION)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, JWT_PRIVATE_KEY, algorithm=JWT_ALGORITHM)
    return encoded_jwt


def verify_token(token: str) -> Dict[str, Any]:
    """
    Verify and decode a JWT token.

    Args:
        token: JWT token string

    Returns:
        Decoded token payload

    Raises:
        HTTPException: If token is invalid, expired, or malformed
    """
    try:
        payload = jwt.decode(
            token,
            JWT_PUBLIC_KEY,
            algorithms=[JWT_ALGORITHM],
            options={"verify_exp": True}
        )
        return payload
    except JWTError as e:
        raise HTTPException(
            status_code=401,
            detail=f"Could not validate credentials: {str(e)}"
        )


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(security)
) -> Dict[str, Any]:
    """
    Dependency to get current user from JWT token.

    Args:
        credentials: HTTP authorization credentials from request header

    Returns:
        User data from token payload

    Raises:
        HTTPException: If token is invalid or user not found
    """
    token = credentials.credentials

    try:
        payload = verify_token(token)
        user_id: str = payload.get("sub")

        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Could not validate credentials - no user ID"
            )

        # Additional check: verify email is in payload
        email: str = payload.get("email")
        if email is None:
            raise HTTPException(
                status_code=401,
                detail="Could not validate credentials - no email"
            )

        # Return user data
        return {
            "user_id": user_id,
            "email": email,
            "name": payload.get("name"),
            "exp": payload.get("exp")
        }

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Could not validate credentials"
        )


def validate_user_id_match(url_user_id: str, token_user_id: str) -> bool:
    """
    Validate that the user ID in the URL matches the user ID in the JWT token.

    Args:
        url_user_id: User ID from URL path parameter
        token_user_id: User ID from JWT token payload

    Returns:
        Boolean indicating if IDs match

    Raises:
        HTTPException: If user IDs don't match (403 Forbidden)
    """
    # Convert to UUID for comparison if needed
    try:
        url_uuid = uuid.UUID(url_user_id) if not isinstance(url_user_id, uuid.UUID) else url_user_id
        token_uuid = uuid.UUID(token_user_id) if not isinstance(token_user_id, uuid.UUID) else token_user_id

        if url_uuid != token_uuid:
            raise HTTPException(
                status_code=403,
                detail="Access forbidden: User ID in URL does not match authenticated user"
            )
        return True
    except ValueError:
        # If conversion to UUID fails
        if str(url_user_id) != str(token_user_id):
            raise HTTPException(
                status_code=403,
                detail="Access forbidden: User ID in URL does not match authenticated user"
            )
        return True


# For development: function to create a mock token
def create_mock_token(user_id: str, email: str, name: Optional[str] = None) -> str:
    """
    Create a mock JWT token for development purposes.
    This should only be used in development environments.
    """
    if os.getenv("ENVIRONMENT") != "development":
        raise Exception("Mock token creation is only allowed in development")

    data = {
        "sub": user_id,
        "email": email,
        "name": name or "Test User",
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(days=7)
    }

    return jwt.encode(data, JWT_PRIVATE_KEY, algorithm=JWT_ALGORITHM)