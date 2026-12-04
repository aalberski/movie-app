import sqlite3
import json
from tmdb import get_movie, get_genres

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
    
    def close(self):
        self.conn.close()


x = MovieDB("testtt.db")