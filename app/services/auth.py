from sqlalchemy.orm import Session
from app.repositories.user import user_repo
from app.schemas.user import UserCreate
from app.core.security import verify_password, get_password_hash
from app.core.exceptions import CredentialsException, BadRequestException
from app.models.user import User

class AuthService:
    @staticmethod
    def authenticate_user(db: Session, email: str, password: str) -> User:
        user = user_repo.get_by_email(db, email=email)
        if not user:
            raise CredentialsException("Incorrect email or password")
        if not verify_password(password, user.hashed_password):
            raise CredentialsException("Incorrect email or password")
        if not user.is_active:
            raise BadRequestException("Inactive user")
        return user

    @staticmethod
    def register_user(db: Session, user_in: UserCreate) -> User:
        user = user_repo.get_by_email(db, email=user_in.email)
        if user:
            raise BadRequestException("The user with this email already exists in the system.")
        return user_repo.create(db, obj_in=user_in)

auth_service = AuthService()
