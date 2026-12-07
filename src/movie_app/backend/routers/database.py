import sqlite3
import pandas as pd
from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from ..config import MOVIE_DB

router = APIRouter(
    prefix="/data", 
    tags=["data"]
)

@router.get("/movies", response_class=HTMLResponse)
def get_movies():
    with sqlite3.connect(MOVIE_DB) as conn:
        df = pd.read_sql(
            "SELECT title, release_date, user_rating, vote_average, runtime "
            "FROM movies ORDER BY user_rating DESC",
            conn
        )
    return df.to_html(index=False)