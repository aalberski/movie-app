import sqlite3
import json
from .tmdb import get_movie, search_movie, get_genres
from .parser import get_tmdb_id
from .fetcher import fetcher

from .config import MOVIE_DB

class MovieDB:
    def __init__(self, path: str):
        self.conn = sqlite3.connect(path)
        self.create_tables()

    def create_tables(self):
        with self.conn:
            self.conn.execute(
                """
                CREATE TABLE IF NOT EXISTS movies(
                    tmdb_id INTEGER PRIMARY KEY,
                    imdb_id TEXT,
                    title TEXT NOT NULL,
                    original_title TEXT,
                    original_language TEXT,
                    overview TEXT,
                    tagline TEXT,
                    status TEXT,
                    release_date TEXT,
                    runtime INTEGER,
                    budget INTEGER,
                    revenue INTEGER,
                    popularity REAL,
                    vote_average REAL,
                    vote_count INTEGER,
                    adult INTEGER DEFAULT 0,
                    softcore INTEGER DEFAULT 0,
                    video INTEGER DEFAULT 0,
                    homepage TEXT,
                    poster_path TEXT,
                    backdrop_path TEXT,
                    belongs_to_collection TEXT,
                    genres TEXT,
                    origin_country TEXT,
                    production_companies TEXT,
                    production_countries TEXT,
                    spoken_languages TEXT
                )
                """
            )
            self.conn.execute(
                """
                CREATE TABLE IF NOT EXISTS genres(
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL
                )
                """
            )
            self.conn.execute(
                """
                CREATE TABLE IF NOT EXISTS movie_genres(
                    movie_id INTEGER REFERENCES movies(tmdb_id),
                    genre_id INTEGER REFERENCES genres(id),
                    PRIMARY KEY (movie_id, genre_id)
                )
                """
            )
    
    def get_id(self, row) -> str:
        title, year, uri = row.Name, row.Year, row[4]
        try:
            tmdb_id = search_movie(title, year)
        except Exception:
            tmdb_id = get_tmdb_id(fetcher.fetch_soup(uri))
        
        return tmdb_id
    
    def add_movie(self, tmdb_id: str):
        movie = get_movie(tmdb_id)
        with self.conn:
            self.conn.execute(
                """
                INSERT INTO movies (tmdb_id, title)
                values(?, ?)
                ON CONFLICT(tmdb_id) DO NOTHING
                """,
                (tmdb_id, movie['title'])
            )
        print(movie['title'])
    
    def add_movies(self, df):
        for row in df.itertuples():
            tmdb_id = self.get_id(row)
            self.add_movie(tmdb_id)


    def close(self):
        self.conn.close()


MovieDatabase = MovieDB(MOVIE_DB)