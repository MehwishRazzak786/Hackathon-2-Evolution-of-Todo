from fastapi import HTTPException, status, Request
from typing import Dict, Optional
import os
from datetime import datetime, timedelta
import jwt  # PyJWT
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError


def verify_jwt_token(request: Request) -> Dict:
    """
    Verify JWT token from Authorization header using the jwt-verify-skill approach.

    Args:
        request: FastAPI request object to extract authorization header

    Returns:
        Dictionary containing user information from the token

    Raises:
        HTTPException: If token is invalid, expired, or missing
    """
    # Get authorization header
    auth_header = request.headers.get("Authorization")

    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing authorization header",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Extract token
    token = auth_header.split(" ")[1]

    # Get secret from environment
    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Server configuration error: missing JWT secret"
        )

    try:
        # Decode token
        payload = jwt.decode(token, secret, algorithms=["HS256"])

        # Extract user_id from token
        user_id = payload.get("user_id")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token: missing user information"
            )

        # Check if token is expired
        exp = payload.get("exp")
        if exp and datetime.fromtimestamp(exp) < datetime.utcnow():
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token has expired"
            )

        # Return user information
        return {
            "user_id": str(user_id),
            "exp": exp,
            "iat": payload.get("iat"),
            "sub": payload.get("sub")
        }

    except ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired"
        )
    except InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Token verification failed: {str(e)}"
        )


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a new JWT access token.

    Args:
        data: Data to encode in the token
        expires_delta: Optional expiration time delta

    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        # Default to 1 hour if not specified
        expire = datetime.utcnow() + timedelta(hours=1)

    to_encode.update({"exp": expire.timestamp()})

    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        raise ValueError("Missing BETTER_AUTH_SECRET environment variable")

    encoded_jwt = jwt.encode(to_encode, secret, algorithm="HS256")
    return encoded_jwt