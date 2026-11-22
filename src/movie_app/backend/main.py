from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .config import FRONTEND
from .routers import letterboxdapi, tmdbapi

app = FastAPI()

app.include_router(letterboxdapi.router)
app.include_router(tmdbapi.router)

app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="Frontend")