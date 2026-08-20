from fastapi import FastAPI

from .database import Base, engine
from . import models
from .routes import router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="URL Shortener API",
    description="A simple URL shortening service built with FastAPI and PostgreSQL",
    version="1.0.0"
)


app.include_router(router)


@app.get("/")
def root():
    return {"message": "URL Shortener API is running"}