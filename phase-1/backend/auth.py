from fastapi import HTTPException, Request
from typing import Dict, Optional
import jwt
import os

def verify_jwt_token(authorization_header: str) -> Dict[str, any]:
    """
    Verifies JWT token using the jwt-verify-skill implementation
    Extracts user_id and validates signature using BETTER_AUTH_SECRET
    """
    if not authorization_header or not authorization_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

    token = authorization_header.replace("Bearer ", "", 1)
    secret = os.getenv("BETTER_AUTH_SECRET")

    if not secret:
        raise HTTPException(status_code=500, detail="Authentication system not properly configured")

    try:
        decoded = jwt.decode(token, secret, algorithms=["HS256"])
        return {"user_id": decoded["sub"]}
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    except Exception:
        raise HTTPException(status_code=401, detail="Unauthorized")

async def get_current_user(request: Request) -> Dict[str, any]:
    """
    FastAPI dependency that uses jwt-verify-skill to authenticate requests
    Extracts user_id and injects it into request.state
    Returns 401 on failure
    """
    auth_header = request.headers.get("Authorization")
    user_data = verify_jwt_token(auth_header)

    # Inject user_id into request.state for access in route handlers
    request.state.user_id = user_data["user_id"]

    return user_data