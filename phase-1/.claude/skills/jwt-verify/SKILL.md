---
name: jwt-verify-skill
description: Securely verifies Better Auth JWT tokens, extracts user_id, validates signature using BETTER_AUTH_SECRET env var, raises 401 on failure
model: claude-3-5-sonnet-20241022
permissions: [read-env, write-log]
---

# JWT Verify Skill

## Purpose

This skill is reusable in FastAPI middleware to authenticate requests. It handles the secure verification of Better Auth JWT tokens, ensuring proper user identification and authorization across the application. The skill provides consistent authentication patterns that can be applied to any protected endpoint.

## How to Use

Claude should call this when implementing auth-protected routes. Use this skill to verify JWT tokens in FastAPI dependencies, middleware, or directly in route handlers when authentication is required. The skill ensures consistent error handling and proper user identification.

## Implementation Steps

### Python Implementation
1. Import required libraries:
   ```python
   import jwt
   import os
   from fastapi import HTTPException, status
   ```

2. Extract token from request headers:
   ```python
   auth_header = request.headers.get("Authorization")
   if not auth_header or not auth_header.startswith("Bearer "):
       raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
   token = auth_header.replace("Bearer ", "", 1)
   ```

3. Get the secret from environment variables:
   ```python
   secret = os.getenv("BETTER_AUTH_SECRET")
   if not secret:
       raise HTTPException(status_code=500, detail="Authentication system not properly configured")
   ```

4. Decode and verify the token:
   ```python
   decoded = jwt.decode(token, secret, algorithms=["HS256"])
   return {"user_id": decoded["sub"]}
   ```

## Error Handling

- **Invalid Token**: If token signature is invalid, return {"error": "Unauthorized", "status": 401}
- **Expired Token**: If token has expired, return {"error": "Unauthorized", "status": 401}
- **Missing Secret**: If BETTER_AUTH_SECRET is not set, return {"error": "Unauthorized", "status": 401}
- **Malformed Token**: If token format is incorrect, return {"error": "Unauthorized", "status": 401}

## Complete Example Implementation

```python
import jwt
import os
from fastapi import HTTPException, Request, Depends, status
from typing import Dict

def verify_jwt_token(authorization_header: str) -> Dict[str, any]:
    """
    Verifies JWT token and returns user information

    Args:
        authorization_header: Full Authorization header value

    Returns:
        Dict containing user information

    Raises:
        HTTPException: With 401 status if token is invalid
    """
    if not authorization_header or not authorization_header.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Missing or invalid Authorization header"
        )

    token = authorization_header.replace("Bearer ", "", 1)
    secret = os.getenv("BETTER_AUTH_SECRET")

    if not secret:
        raise HTTPException(
            status_code=500,
            detail="Authentication system not properly configured"
        )

    try:
        decoded = jwt.decode(token, secret, algorithms=["HS256"])
        return {"user_id": decoded["sub"]}
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    except Exception:
        raise HTTPException(status_code=401, detail="Unauthorized")

# FastAPI dependency usage
async def get_current_user(request: Request):
    auth_header = request.headers.get("Authorization")
    return verify_jwt_token(auth_header)
```

## Example Usage in FastAPI Dependency

```python
from fastapi import Depends

@app.get("/protected-endpoint")
async def protected_route(user: dict = Depends(get_current_user)):
    user_id = user["user_id"]
    # Process request with authenticated user context
    return {"message": f"Access granted for user {user_id}"}
```

## Integration Points

- Use as FastAPI dependency in protected routes
- Integrate into middleware for automatic request authentication
- Apply in background tasks that require user context
- Implement in WebSocket connections for authenticated real-time features