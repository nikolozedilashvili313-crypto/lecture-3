import os
os.environ["DISABLE_SQLALCHEMY_CEXT_RUNTIME"] = "1"

from sqlalchemy import Boolean, Integer, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


DATABASE_URL = "postgresql+pg8000://postgres:Paroli11@localhost:5432/library_db"

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass



class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    author: Mapped[str] = mapped_column(String(255), nullable=False)
    published_year: Mapped[int] = mapped_column(Integer, nullable=True)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True)
    page_count: Mapped[int] = mapped_column(Integer, nullable=True)
    isbn: Mapped[str] = mapped_column(String(20), unique=True, nullable=True)

    def __repr__(self):
        status = "ხელმისაწვდომია" if self.is_available else "გაცემულია"
        return (
            f"[{self.id}] {self.title} - {self.author} "
            f"({self.published_year}) | {status}"
        )


class Reader(Base):
    __tablename__ = "readers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)


def init_db():
    Base.metadata.create_all(engine)


def add_book(title, author, published_year):
    with Session() as session:
        book = Book(title=title, author=author, published_year=published_year)
        session.add(book)
        session.commit()
        print(f"წიგნი დაემატა: {title}")



def get_all_books():
    with Session() as session:
        return session.scalars(select(Book).order_by(Book.id)).all()


def get_available_books():
    with Session() as session:
        stmt = select(Book).where(Book.is_available.is_(True)).order_by(Book.id)
        return session.scalars(stmt).all()


def find_books_by_author(author):
    with Session() as session:
        stmt = select(Book).where(Book.author.ilike(f"%{author}%")).order_by(Book.id)
        return session.scalars(stmt).all()



def borrow_book(book_id):
    with Session() as session:
        book = session.get(Book, book_id)
        if book is None:
            print(f"წიგნი ID={book_id} ვერ მოიძებნა.")
            return
        if not book.is_available:
            print(f"წიგნი '{book.title}' უკვე გაცემულია.")
            return
        book.is_available = False
        session.commit()
        print(f"წიგნი '{book.title}' წარმატებით გაიცა.")



def delete_book(book_id):
    with Session() as session:
        book = session.get(Book, book_id)
        if book is None:
            print(f"წაშლა შეუძლებელია: ID={book_id} არ არსებობს.")
            return
        title = book.title
        session.delete(book)
        session.commit()
        print(f"წიგნი '{title}' წაიშალა.")


def print_books(books):
    if not books:
        print("  (ცარიელია)")
    for b in books:
        print(" ", b)


def main():
    #init_db()

    if not get_all_books():
        add_book("ვეფხისტყაოსანი", "შოთა რუსთაველი", 1200)
        add_book("მტკვრის პირას", "ილია ჭავჭავაძე", 1887)
        add_book("1984", "George Orwell", 1949)
        add_book("Animal Farm", "George Orwell", 1945)
        add_book("The Hobbit", "J.R.R. Tolkien", 1937)

    print("\n ყველა წიგნი:")
    print_books(get_all_books())

    print("\n ავტორი: Orwell")
    print_books(find_books_by_author("orwell"))

    print("\n წიგნის გაცემა:")
    borrow_book(1)
    borrow_book(1) 
    borrow_book(999)  

    print("\n ხელმისაწვდომი წიგნები:")
    print_books(get_available_books())

    print("\n წაშლა:")
    delete_book(5)
    delete_book(999)  

    print("\n საბოლოო სია:")
    print_books(get_all_books())


if __name__ == "__main__":
    main()