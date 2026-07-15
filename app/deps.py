"""
Auth dependencies.

Two layers, on purpose:
- get_current_user: answers "who are you?" -> 401 if we can't tell
  (no token, garbage token, expired token, or the token names a user
  that no longer exists).
- get_current_active_user: answers "are you allowed?" -> 403 if we
  know exactly who you are, but you're not permitted (here: account
  deactivated). This is the honest split between "not authenticated"
  and "authenticated but not authorized" that 401-vs-403 is about.
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.security import decode_access_token

# tokenUrl just points Swagger's "Authorize" button at our login route.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    unauthenticated = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    email = decode_access_token(token)
    if email is None:
        raise unauthenticated  # missing, malformed, or expired token

    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise unauthenticated  # token is well-formed but names no one real

    return user


def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="This account has been deactivated",
        )
    return current_user
