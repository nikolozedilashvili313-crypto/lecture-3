from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import movies

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(movies.router)