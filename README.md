# Auth Service

This project is a small FastAPI authentication service that demonstrates the core backend auth flow:

- user registration
- hashed password storage with bcrypt
- login with JWT-based access tokens
- a protected route that returns the current user only when authenticated
- honest 401 and 403 responses for unauthenticated vs. unauthorized access

## Features

- Register a user at POST /auth/register
- Log in with email/password at POST /auth/login
- Access the protected route at GET /users/me
- Uses SQLite for local development
- Includes tests for the auth behavior

## Run locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open:

- http://127.0.0.1:8000/docs for the Swagger UI
- http://127.0.0.1:8000 for a simple health check

Set a strong secret for production-like use:

```bash
export AUTH_SECRET_KEY=$(openssl rand -hex 32)
```

## API overview

| Method | Path | Auth required | Purpose |
|--------|------|---------------|---------|
| POST | /auth/register | No | Create a new user |
| POST | /auth/login | No | Sign in and receive a bearer token |
| GET | /users/me | Yes | Return the authenticated user |

## Project structure

```text
app/
├── main.py          # FastAPI app entrypoint
├── config.py        # JWT and secret settings
├── database.py      # SQLAlchemy setup
├── deps.py          # Authentication and authorization dependencies
├── models.py        # User model
├── schemas.py       # Request/response schemas
├── security.py      # Password hashing and token helpers
└── routers/
    ├── auth.py      # Login and registration routes
    └── users.py     # Protected route
```

## Notes

The service intentionally uses the standard 401 vs 403 split:
- 401 means the caller is not authenticated
- 403 means the caller is authenticated but not allowed

This makes the app a good foundation for future work such as roles, ownership checks, and tenant isolation.
