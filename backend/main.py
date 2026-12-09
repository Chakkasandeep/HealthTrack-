from fastapi import FastAPI

from backend.database import engine, Base
from backend import models
from backend.routes import symptoms


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="HealthTrack API",
    description="Patient Symptom Tracking Application",
    version="1.0.0"
)


app.include_router(symptoms.router)


@app.get("/")
def home():

    return {
        "message": "Welcome to HealthTrack API",
        "status": "running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }