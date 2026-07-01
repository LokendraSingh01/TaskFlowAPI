from fastapi import FastAPI

from app.database.database import Base, engine
from app.models.role import Role
from app.models.user import User

from app.api.user import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Flow API")

app.include_router(user_router)


@app.get("/")
def home():
    return {"message": "Task Flow API Running"}