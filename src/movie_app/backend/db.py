# Sqlite3 database to store list of movies

import sqlite3
import json
from .tmdb import search_movie, get_user_list
from .models import Movie
from .elo import update_ratings

def build_letterboxd_db(datafile, database):
    conn = sqlite3.connect(database)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS movies(
            tmdb_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            data TEXT NOT NULL,
            elo_rating REAL DEFAULT 1500,
            comparisons_count DEFAULT 0
        )
        """
    )
    for index, row in datafile.iterrows():
        try:
            save_movie(conn, search_movie(row['Name'], row['Year']))
        except Exception as e:
            print(f'Failed to save {row['Name']} {e}')
    conn.commit()
    conn.close()

def build_tmdb_db(account_id, session_id, database):
    conn = sqlite3.connect(database)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS movies(
            tmdb_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            data TEXT NOT NULL,
            elo_rating REAL DEFAULT 1500,
            comparisons_count DEFAULT 0
        )
        """
    )
    tmdb_movies = get_user_list(account_id, session_id)

    for movie in tmdb_movies:
        save_movie(conn, movie)
    
    print("All Done")
    conn.commit()
    conn.close()

def save_movie(conn: sqlite3.Connection, movie: Movie) -> None:
    conn.execute(
        """
            INSERT OR REPLACE INTO movies(tmdb_id, title, data) VALUES (?,?,?)
        """,
        (movie.id, movie.title, movie.model_dump_json())
    )
    conn.commit()

def get_pair(database):
    conn = sqlite3.connect(database)
    conn.row_factory= sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, title, poster_path FROM movies ORDER BY comparisons_count ASC, RANDOM() LIMIT 2
        """
    )
    x = cursor.fetchone()
    y = cursor.fetchone()

    conn.close()
    return dict(x), dict(y)

def update_elo(db, winner, loser):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()
    
    # Fetch current winner ELO
    cursor.execute("SELECT id, elo_rating, comparisons_count FROM movies WHERE id = ?", (winner,))
    winner_row = cursor.fetchone()

    # Fetch current loser ELO 
    cursor.execute("SELECT id, elo_rating, comparisons_count FROM movies WHERE id = ?", (loser,))
    loser_row = cursor.fetchone()

    new_elo = update_ratings(winner_row[1], loser_row[1])

    # Update winner ELO
    cursor.execute("UPDATE movies SET elo_rating = ?, comparisons_count = ? WHERE id = ?", (new_elo[0], winner_row[2] + 1, winner))

    # Update loser ELO
    cursor.execute("UPDATE movies SET elo_rating = ?, comparisons_count = ? WHERE id = ?", (new_elo[1], loser_row[2] + 1, loser))


    cursor.execute("INSERT INTO comparisons(movie_a_id, movie_b_id, winner_id, timestamp) VALUES(?,?,?,?)", (winner, loser, winner, str(datetime.now().time())))

    conn.commit()
    conn.close()

def movie_leaderboard(database) -> str:
    conn = sqlite3.connect(database)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT title FROM movies ORDER BY elo_rating DESC
        """
    )
    rows = cursor.fetchall()
    leaderboard = rows
    return leaderboard
