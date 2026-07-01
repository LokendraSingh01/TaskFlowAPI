from fastapi import FastAPI

from app.database.database import Base, engine

# Import models
from app.models.role import Role
from app.models.user import User

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Flow API")


@app.get("/")
def home():
    return {"message": "Task Flow API is running"}