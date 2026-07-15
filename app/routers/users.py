from fastapi import APIRouter, Depends

from app.models import User
from app.schemas import UserOut
from app.deps import get_current_active_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserOut)
def read_current_user(current_user: User = Depends(get_current_active_user)):
    """
    The protected route the assignment asks for.

    - No token / bad token / expired token -> 401 (get_current_user)
    - Valid token but account deactivated  -> 403 (get_current_active_user)
    - Valid token, active account          -> 200, this user's own data
    """
    return current_user
