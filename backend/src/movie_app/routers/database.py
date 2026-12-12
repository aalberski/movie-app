import sqlite3
import pandas as pd
from fastapi import APIRouter
# from fastapi.responses import HTMLResponse
from ..config import MOVIE_DB

router = APIRouter(
    prefix="/data", 
    tags=["data"]
)

@router.get("/movies")
def get_movies():
    with sqlite3.connect(MOVIE_DB) as conn:
        df = pd.read_sql(
            "SELECT tmdb_id, title, release_date, user_rating, vote_average, runtime "
            "FROM movies ORDER BY user_rating DESC",
            conn
        )
    # return df.to_html(index=False)
    return df.to_dict(orient="records")

@router.get("/genres")
def get_genres():
    with sqlite3.connect(MOVIE_DB) as conn:
        df = pd.read_sql(
            "SELECT id, name "
            "FROM genres ORDER BY id",
            conn
        )
    # return df.to_html(index=False)
    return df.to_dict(orient="records")

@router.delete("/reset")
def reset_database():
    with sqlite3.connect(MOVIE_DB) as conn:
        conn.execute("DELETE FROM movies")
        conn.execute("DELETE FROM movie_genres")
        conn.execute("DELETE FROM genres")
    return {"status": "ok"}