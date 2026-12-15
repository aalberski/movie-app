import logging

from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# from .config import FRONTEND
from .config import PROJECT_ROOT
from .routers import letterboxd, tmdb, database

logging.basicConfig(level=logging.INFO)

app = FastAPI()

# Allow traffic from React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(letterboxd.router, prefix="/api")
app.include_router(tmdb.router, prefix="/api")
app.include_router(database.router, prefix="/api")

dist = PROJECT_ROOT.parent / "frontend" / "dist"
if dist.exists():
    app.mount("/", StaticFiles(directory=dist, html=True), name="frontend")

