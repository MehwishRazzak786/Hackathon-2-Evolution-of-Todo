# CLAUDE.md - JWT Authentication Implementation

## Overview
This document describes the JWT authentication middleware implementation in the FastAPI backend using the reusable `jwt-verify-skill`.

## Reference Specifications
- @specs/features/authentication.md
- @specs/api/rest-endpoints.md

## Authentication Middleware Implementation

### jwt-verify-skill Integration
The authentication system utilizes the reusable `jwt-verify-skill` which:
- Securely verifies Better Auth JWT tokens
- Extracts user_id from validated tokens
- Validates signature using BETTER_AUTH_SECRET environment variable
- Raises HTTP 401 on failure

### Key Components

#### 1. verify_jwt_token Function
- Implements the core JWT verification logic from jwt-verify-skill
- Extracts token from Authorization header
- Validates token signature against BETTER_AUTH_SECRET
- Returns user_id from decoded token payload
- Handles error cases appropriately (expired, invalid, missing secret)

#### 2. get_current_user Dependency
- FastAPI dependency that calls jwt-verify-skill
- Extracts user_id and makes it available to route handlers
- Returns 401 HTTPException on authentication failure
- Can be injected into route handlers using `Depends()`

#### 3. auth_middleware
- Global middleware that applies authentication to all requests
- Automatically validates JWT tokens for protected endpoints
- Injects user_id into request.state for access in route handlers
- Skips validation for public endpoints (login, register, docs)
- Returns 401 for unauthorized requests to protected endpoints

### Usage in Route Handlers
```python
@app.get("/todos")
async def get_todos(request: Request):
    # Access user_id from request.state (set by middleware)
    user_id = request.state.user_id
    # Return user-specific data
    return {"message": f"Todos for user {user_id}", "user_id": user_id}

@app.get("/profile")
async def get_profile(current_user: Dict = Depends(get_current_user)):
    # Access user_id via dependency injection
    user_id = current_user["user_id"]
    return {"user_id": user_id, "message": "User profile data"}
```

### Security Features
- Token signature validation using BETTER_AUTH_SECRET
- Automatic expiration checking
- User isolation through user_id extraction
- Proper error handling without information disclosure
- Protection against unauthorized access to user data

### Environment Variables
- `BETTER_AUTH_SECRET`: Secret key for JWT signature validation

### Error Responses
- 401 Unauthorized for invalid/missing tokens
- Clear error messages without exposing internal details
- Consistent error format across all protected endpoints

## Integration Points
- All protected API endpoints automatically validate JWT tokens
- User-specific data access enforced through user_id extraction
- Seamless integration with Better Auth system
- Reusable authentication logic through jwt-verify-skill