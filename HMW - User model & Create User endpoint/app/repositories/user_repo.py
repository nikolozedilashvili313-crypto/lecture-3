from fastapi import APIRouter, status
from app.schemas.user import UserCreateSchema, UserResponseSchema
from app.services import user_service 

router = APIRouter(prefix="/users", tags=["users"])

@router.post("", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreateSchema):
    return user_service.create_user(None, payload)
