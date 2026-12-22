import json
import sqlite3
import pandas as pd
from fastapi import APIRouter, HTTPException
from ..config import MOVIE_DB

router = APIRouter(
    prefix="/data", 
    tags=["data"]
)

JSON_COLUMNS = (
    "belongs_to_collection",
    "genres",
    "origin_country",
    "production_companies",
    "production_countries",
    "spoken_languages",
)
BOOL_COLUMNS = ("adult", "softcore", "video")

@router.get("/movies")
def get_movies():
    # sqlite3.Row keeps NULLs as None; pandas would turn them into NaN, which isn't valid JSON
    with sqlite3.connect(MOVIE_DB) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM movies ORDER BY user_rating DESC").fetchall()

    movies = []
    for row in rows:
        movie = dict(row)
        for col in JSON_COLUMNS:
            movie[col] = json.loads(movie[col]) if movie[col] is not None else None
        for col in BOOL_COLUMNS:
            movie[col] = bool(movie[col])
        movies.append(movie)
    return movies

@router.get("/genres")
def get_genres():
    with sqlite3.connect(MOVIE_DB) as conn:
        df = pd.read_sql(
            "SELECT id, name "
            "FROM genres ORDER BY id",
            conn
        )
    return df.to_dict(orient="records")

@router.delete("/reset")
def reset_database():
    with sqlite3.connect(MOVIE_DB) as conn:
        conn.execute("DELETE FROM movies")
        conn.execute("DELETE FROM movie_genres")
        conn.execute("DELETE FROM genres")
    return {"status": "ok"}