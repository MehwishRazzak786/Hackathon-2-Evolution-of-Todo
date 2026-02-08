from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
import jwt
import os
from typing import Dict, Optional
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from routers import tasks
from models import create_db_and_tables
from auth import verify_jwt_token, get_current_user

app = FastAPI(title="Todo API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables on startup
@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    """
    Authentication middleware that applies jwt-verify-skill to all requests
    Extracts user_id and injects into request.state
    Returns 401 on failure for protected endpoints
    """
    # Define public endpoints that don't require authentication
    public_endpoints = [
        "/auth/register", "/auth/login", "/auth/logout",
        "/docs", "/redoc", "/openapi.json",
        "/", "/favicon.ico"  # Add root and favicon as public
    ]

    # Check if the request path starts with any public endpoint
    is_public = any(request.url.path.startswith(ep) for ep in public_endpoints)

    # Skip authentication for public endpoints
    if is_public:
        response = await call_next(request)
        return response

    # For protected endpoints, validate JWT token
    auth_header = request.headers.get("Authorization")

    if auth_header:
        try:
            user_data = verify_jwt_token(auth_header)
            request.state.user_id = user_data["user_id"]
        except HTTPException:
            # Re-raise HTTP exceptions (like 401 Unauthorized)
            raise
        except Exception:
            # For any other errors during token verification
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    else:
        # If no auth header is provided for protected endpoints
        raise HTTPException(status_code=401, detail="Authorization header required")

    response = await call_next(request)
    return response

# Example protected route using the authentication
@app.get("/todos")
async def get_todos(request: Request):
    """
    Example protected endpoint that uses the authenticated user_id
    """
    user_id = request.state.user_id
    return {"message": f"Todos for user {user_id}", "user_id": user_id}

# Example endpoint that uses the dependency directly
@app.get("/profile")
async def get_profile(current_user: Dict = Depends(get_current_user)):
    """
    Example endpoint using the get_current_user dependency
    """
    user_id = current_user["user_id"]
    return {"user_id": user_id, "message": "User profile data"}

# Include the tasks router with the specified prefix
app.include_router(tasks.router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)