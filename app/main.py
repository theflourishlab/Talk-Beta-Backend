from fastapi import FastAPI
from .database import engine, Base
from .routers import exercises

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="TalkBeta Backend")

app.include_router(exercises.router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "TalkBeta Backend is running"}
