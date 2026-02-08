# REST API Endpoints Specification

## Overview
This specification defines the REST API endpoints for the Todo application with proper authentication and authorization.

## Base URL
- Production: `https://api.todoapp.com/v1`
- Development: `http://localhost:8000/v1`

## Authentication
All endpoints (except authentication endpoints) require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Endpoints

### Authentication Endpoints (Public)
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `POST /auth/logout` - User logout
- `GET /auth/me` - Get current user info

### Todo Endpoints (Protected)
- `GET /todos` - Get user's todos with optional filtering
  - Query params: `status` (all|active|completed), `limit`, `offset`
- `POST /todos` - Create new todo
  - Body: `{ "title": "Todo title", "description": "Optional description", "due_date": "YYYY-MM-DD" }`
- `GET /todos/{id}` - Get specific todo
- `PUT /todos/{id}` - Update specific todo
  - Body: `{ "title": "Updated title", "description": "Updated description", "due_date": "YYYY-MM-DD", "status": "active|completed" }`
- `DELETE /todos/{id}` - Delete specific todo
- `PATCH /todos/{id}/complete` - Mark todo as completed
- `PATCH /todos/{id}/activate` - Mark todo as active

### User Profile Endpoints (Protected)
- `GET /profile` - Get user profile
- `PUT /profile` - Update user profile

## Request/Response Format
- Content-Type: application/json
- Request bodies in JSON format
- Response bodies in JSON format

## Authentication Headers
- All protected endpoints require `Authorization: Bearer <token>`
- Middleware validates JWT and extracts user_id
- Requests without valid token return 401 Unauthorized

## Error Responses
- Format: `{ "error": "error_message", "status": http_status_code }`
- Common errors:
  - 400: Bad Request - Invalid request format
  - 401: Unauthorized - Missing or invalid token
  - 403: Forbidden - Insufficient permissions
  - 404: Not Found - Resource does not exist
  - 500: Internal Server Error - Unexpected server error

## Rate Limiting
- 100 requests per minute per IP address
- 1000 requests per hour per authenticated user