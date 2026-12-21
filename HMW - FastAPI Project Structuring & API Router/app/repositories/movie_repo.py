from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.models.movie import Movie


class MovieRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[Movie]:
        stmt = select(Movie).where(Movie.is_deleted.is_(False))
        return list(self.db.scalars(stmt).all())

    def count(self) -> int:
        stmt = select(func.count()).select_from(Movie).where(Movie.is_deleted.is_(False))
        return self.db.scalar(stmt) or 0

    def get_by_id(self, movie_id: int) -> Movie | None:
        stmt = select(Movie).where(Movie.id == movie_id, Movie.is_deleted.is_(False))
        return self.db.scalar(stmt)

    def create(self, movie: Movie) -> Movie:
        self.db.add(movie)
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def save(self, movie: Movie) -> Movie:
        self.db.add(movie)
        self.db.commit()
        self.db.refresh(movie)
        return movie
