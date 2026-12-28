from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class UserCreateSchema(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

    @field_validator("password")
    @classmethod
    def check_password_bytes(cls, value: str) -> str:
        if len(value.encode()) > 72:  # bcrypt-ის ლიმიტი
            raise ValueError("Password is too long")
        return value


class UserResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    is_active: bool