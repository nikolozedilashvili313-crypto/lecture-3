from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.movie import MovieCreate, MovieResponse, MovieUpdate
from app.services.movie_service import MovieService

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.get("", response_model=list[MovieResponse])
def get_movies(db: Session = Depends(get_db)):
    return MovieService(db).list_movies()


@router.get("/{movie_id}", response_model=MovieResponse)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    return MovieService(db).get_movie(movie_id)


@router.post("", response_model=MovieResponse, status_code=status.HTTP_201_CREATED)
def create_movie(data: MovieCreate, db: Session = Depends(get_db)):
    return MovieService(db).create_movie(data)


@router.patch("/{movie_id}", response_model=MovieResponse)
def update_movie(movie_id: int, data: MovieUpdate, db: Session = Depends(get_db)):
    return MovieService(db).update_movie(movie_id, data)


@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    MovieService(db).soft_delete_movie(movie_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
