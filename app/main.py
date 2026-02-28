from app.models import user
from fastapi import FastAPI
from app.database import Base, engine

app = FastAPI(title="Task Scheduler API")

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Task Scheduler API Running"}