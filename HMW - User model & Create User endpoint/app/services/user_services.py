from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.core.security import hash_password
from app.repositories import user_repo
from app.schemas.user import UserCreateSchema


def create_user(db: Session, payload: UserCreateSchema):
    existing = user_repo.get_by_email(db, payload.email)
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    hashed = hash_password(payload.password)
    return user_repo.create(db, email=payload.email, hash_password=hashed)
