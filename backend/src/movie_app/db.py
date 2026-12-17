import sqlite3
import json
import logging
import pandas as pd
from .config import WORKERS_LIMIT
from .parser import get_tmdb_id
from .fetcher import fetcher
from .tmdb import tmdb
from concurrent.futures import ThreadPoolExecutor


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
                    user_rating REAL,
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
    
    def get_id(self, row) -> str | None:
        title, year, uri = row.Name, row.Year, row[4]
        logging.info(f"Searching for {title}")
        try:
            return tmdb.search_movie(title, year)
        except Exception as e:
            logging.info(f"TMDB search failed for {title} ({e}), trying Letterboxd")

        try:
            return get_tmdb_id(fetcher.fetch_soup(uri))
        except Exception as e:
            logging.warning(f"Could not find a TMDB id for {title} ({year}): {e}")
            return None
    
    def add_movie(self, movie: dict, rating=None):
        rating = None if pd.isna(rating) else float(rating)
        logging.info(f"Adding {movie["title"]}")
        with self.conn:
            self.conn.execute(
                """
                INSERT INTO movies (tmdb_id, imdb_id, title, user_rating, original_title, original_language, overview, tagline, status, release_date,
                runtime, budget, revenue, popularity, vote_average, vote_count, adult, softcore, video, homepage, poster_path, backdrop_path,
                belongs_to_collection, genres, origin_country, production_companies, production_countries, spoken_languages)
                values(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(tmdb_id) DO UPDATE SET user_rating = excluded.user_rating
                """,
                (
                    movie['id'],
                    movie['imdb_id'],
                    movie['title'],
                    rating,
                    movie['original_title'],
                    movie['original_language'],
                    movie['overview'],
                    movie['tagline'],
                    movie['status'],
                    movie['release_date'],
                    movie['runtime'],
                    movie['budget'],
                    movie['revenue'],
                    movie['popularity'],
                    movie['vote_average'],
                    movie['vote_count'],
                    movie['adult'],
                    movie['softcore'],
                    movie['video'],
                    movie['homepage'],
                    movie['poster_path'],
                    movie['backdrop_path'],
                    json.dumps(movie['belongs_to_collection']),
                    json.dumps(movie['genres']),
                    json.dumps(movie['origin_country']),
                    json.dumps(movie['production_companies']),
                    json.dumps(movie['production_countries']),
                    json.dumps(movie['spoken_languages']),
                )
            )
            for genre in movie['genres']:
                self.conn.execute(
                    """INSERT INTO genres (id, name) values(?, ?) ON CONFLICT(id) DO NOTHING""",
                    (genre['id'], genre['name'])
                )
                self.conn.execute(
                    """INSERT OR IGNORE INTO movie_genres (movie_id, genre_id) values(?, ?)""",
                    (movie['id'], genre['id'])
                )

    def add_movies(self, df) -> list[str]:
        rows = list(df.itertuples())

        with ThreadPoolExecutor(max_workers=WORKERS_LIMIT) as pool:
            tmdb_ids = list(pool.map(self.get_id, rows))

            found = [(row, tid) for row, tid in zip(rows, tmdb_ids) if tid is not None]
            failed = [row.Name for row, tid in zip(rows, tmdb_ids) if tid is None]

            movies = list(pool.map(tmdb.get_movie, [tid for _, tid in found]))

        for (row, _), movie in zip(found, movies):
            rating = getattr(row, "Rating", None)
            self.add_movie(movie, rating * 2 if rating is not None else None)

        return failed
        
    def sync_movies(self, movie_list):
        ids, ratings = zip(*movie_list)

        with ThreadPoolExecutor(max_workers=WORKERS_LIMIT) as pool:
            movies = list(pool.map(tmdb.get_movie, ids))

        for movie, rating in zip(movies, ratings):
            self.add_movie(movie, rating)
    
    

    def close(self):
        self.conn.close()


MovieDatabase = MovieDB(MOVIE_DB)