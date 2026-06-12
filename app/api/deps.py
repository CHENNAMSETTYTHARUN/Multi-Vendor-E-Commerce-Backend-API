from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from app.core.config import settings
from app.db.database import get_db
from app.core.exceptions import InvalidTokenException, CredentialsException, NotFoundException, ForbiddenException
from app.schemas.token import TokenPayload
from app.models.user import User
from app.repositories.user import user_repo

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/login")

def get_current_user(
    db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)
) -> User:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        token_data = TokenPayload(**payload)
        if token_data.type != "access":
            raise InvalidTokenException()
    except JWTError:
        raise InvalidTokenException()
    user = user_repo.get(db, id=int(token_data.sub))
    if not user:
        raise NotFoundException("User not found")
    return user

def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    if not current_user.is_active:
        raise CredentialsException("Inactive user")
    return current_user

class RoleChecker:
    def __init__(self, allowed_roles: list[str]):
        self.allowed_roles = allowed_roles

    def __call__(self, user: User = Depends(get_current_active_user)):
        if user.role.name not in self.allowed_roles:
            raise ForbiddenException("You do not have enough permissions to access this resource")
        return user
