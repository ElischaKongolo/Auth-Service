"""
Settings loaded from environment variables (a .env file works too, via
python-dotenv or your shell). Never hardcode SECRET_KEY in real code —
the fallback below is only so this runs out of the box in dev.
"""
import os
import warnings

SECRET_KEY = os.environ.get("AUTH_SECRET_KEY")
if not SECRET_KEY:
    SECRET_KEY = "dev-only-insecure-secret-change-me"
    warnings.warn(
        "AUTH_SECRET_KEY is not set — using an insecure dev default. "
        "Set a real secret before deploying (e.g. `openssl rand -hex 32`).",
        stacklevel=2,
    )

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
