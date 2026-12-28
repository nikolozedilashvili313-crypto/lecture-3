from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user import UserCreateSchema, UserResponseSchema
from app.services.user_service import UserService

router = APIRouter(tags=["users"])


def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)


@router.post(
    "/users",
    response_model=UserResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    data: UserCreateSchema, service: UserService = Depends(get_user_service)
):
    return service.create_user(data)