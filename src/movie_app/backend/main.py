import logging

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .config import FRONTEND
from .routers import letterboxd, tmdb, database

logging.basicConfig(level=logging.INFO)

app = FastAPI()

app.include_router(letterboxd.router)
app.include_router(tmdb.router)
app.include_router(database.router)

app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="Frontend")

