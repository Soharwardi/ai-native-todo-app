from fastapi import Depends, HTTPException, status
from sqlmodel import Session
from ..database.database import get_session
from ..core.security import get_current_user
from ..models.user import User


def get_current_active_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """Get the current active user, raising an exception if the user is inactive."""
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user"
        )
    return current_user


# Dependency for database session
SessionDep = Depends(get_session)

# Dependency for current user
CurrentUserDep = Depends(get_current_active_user)

# Dependency for optional current user (for routes that work for both auth and non-auth users)
OptionalUserDep = Depends(lambda token: get_current_user(token, get_session()) if token else None)