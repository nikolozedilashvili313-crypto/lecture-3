from sqlalchemy import Boolean, Integer, String, select
from sqlalchemy.orm import Mapped, Session, mapped_column

from database import Base


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    author: Mapped[str] = mapped_column(String(150), nullable=False)
    pages: Mapped[int] = mapped_column(Integer, nullable=False)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


def seed_books(db: Session) -> None:
    existing_book = db.scalar(select(Book).limit(1))
    if existing_book is not None:
        return

    sample_books = [
        Book(title="ვეფხისტყაოსანი", author="შოთა რუსთაველი", pages=320, is_available=True),
        Book(title="1984", author="ჯორჯ ორუელი", pages=328, is_available=True),
        Book(title="პატარა უფლისწული", author="ანტუან დე სენტ-ეგზიუპერი", pages=112, is_available=False),
        Book(title="დათა თუთაშხია", author="ჭაბუა ამირეჯიბი", pages=720, is_available=True),
    ]
    db.add_all(sample_books)
    db.commit()
