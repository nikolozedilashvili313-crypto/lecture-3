from fastapi import FastAPI

from app.database import Base, engine
from app.models import revoked_token, user  
from app.routers import auth
from app.routers.users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(users_router)
app.include_router(auth.router)