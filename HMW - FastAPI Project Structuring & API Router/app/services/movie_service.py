from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.models.movie import Movie
from app.repositories.movie_repo import MovieRepository
from app.schemas.movie import MovieCreate, MovieUpdate


class MovieService:
    def __init__(self, db: Session):
        self.repo = MovieRepository(db)

    def list_movies(self) -> list[Movie]:
        return self.repo.get_all()

    def get_movie(self, movie_id: int) -> Movie:
        movie = self.repo.get_by_id(movie_id)
        if not movie:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
        return movie

    def create_movie(self, data: MovieCreate) -> Movie:
        movie = Movie(
            title=data.title,
            director=data.director,
            release_year=data.release_year,
            duration_minutes=data.duration_minutes,
            is_deleted=False,
        )
        return self.repo.create(movie)

    def update_movie(self, movie_id: int, data: MovieUpdate) -> Movie:
        movie = self.get_movie(movie_id)
        updates = data.model_dump(exclude_unset=True)
        for field, value in updates.items():
            setattr(movie, field, value)
        return self.repo.save(movie)

    def soft_delete_movie(self, movie_id: int) -> None:
        movie = self.get_movie(movie_id)
        movie.is_deleted = True
        self.repo.save(movie)
