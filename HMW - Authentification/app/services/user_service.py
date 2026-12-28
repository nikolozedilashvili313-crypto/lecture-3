from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User
from app.repositories.user_repo import UserRepository
from app.schemas.user import UserCreateSchema


class UserService:
    def __init__(self, db: Session):
        self.users = UserRepository(db)

    def create_user(self, data: UserCreateSchema) -> User:
        if self.users.get_by_email(data.email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )
        return self.users.create(data.email, hash_password(data.password))