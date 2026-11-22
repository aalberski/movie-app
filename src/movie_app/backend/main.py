from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .config import FRONTEND
from .routers import letterboxd, tmdb, ranker

app = FastAPI()

app.include_router(letterboxd.router)
app.include_router(tmdb.router)
app.include_router(ranker.router)

app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="Frontend")