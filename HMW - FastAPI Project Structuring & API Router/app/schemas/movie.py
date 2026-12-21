from pydantic import BaseModel, ConfigDict


class MovieCreate(BaseModel):
    title: str
    director: str
    release_year: int | None = None
    duration_minutes: int


class MovieUpdate(BaseModel):
    title: str | None = None
    director: str | None = None
    release_year: int | None = None
    duration_minutes: int | None = None


class MovieResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    director: str
    release_year: int | None = None
    duration_minutes: int
    is_deleted: bool
