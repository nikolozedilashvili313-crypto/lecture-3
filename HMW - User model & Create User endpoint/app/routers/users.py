from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.repositories.user_repo import get_db

from app.schemas.user import UserCreateSchema, UserResponseSchema
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreateSchema, db: Session = Depends(get_db)):
    return user_service.create_user(db, payload)
