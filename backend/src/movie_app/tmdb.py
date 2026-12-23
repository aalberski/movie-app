import json
import requests
from requests.adapters import HTTPAdapter
from .config import WORKERS_LIMIT, TMDB_API_KEY
from fake_useragent import UserAgent
import pandas as pd
from rich import print

class TMDBCaller:
    def __init__(self):
        self.ua = UserAgent()
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': self.ua.random})
        self.session.mount("https://", HTTPAdapter(pool_connections=1, pool_maxsize=WORKERS_LIMIT))
        self.api_key = TMDB_API_KEY

    def get_request_token(self) -> str:
        response = self.session.get("https://api.themoviedb.org/3/authentication/token/new", params = {"api_key": self.api_key})
        return response.json()["request_token"]

    def create_session(self, request_token: str) -> str | None:
        response = self.session.get("https://api.themoviedb.org/3/authentication/session/new", params = {"api_key": self.api_key, "request_token": request_token})
        if(response.json()["success"] == False):
            raise RuntimeError(response.json()["status_message"])
        return response.json()["session_id"]

    def get_account(self, session_id: str) -> str | None:
        response = self.session.get("https://api.themoviedb.org/3/account", params = {"api_key": self.api_key, "session_id": session_id})
        return response.json()["id"]

    def get_account_movies(self, session_id: str, account_id: str) -> list[tuple[int, float]]:
        movies = []
        page, total_pages = 1, 1

        while page <= total_pages:
            response = self.session.get(f"https://api.themoviedb.org/3/account/{account_id}/rated/movies", params = {"api_key": self.api_key, "session_id": session_id, "page": page})
            data = response.json()

            total_pages = data["total_pages"]
            movies.extend((movie["id"], movie["rating"]) for movie in data["results"])
            page += 1
        
        if not movies:
            raise ValueError("No movies found")
        
        return movies

    def get_movie(self, movie_id: str):
        response = self.session.get(f"https://api.themoviedb.org/3/movie/{movie_id}", params = {"api_key": self.api_key})
        return response.json()

    def search_movie(self, title: str, year: str) -> str | None:
        response = self.session.get("https://api.themoviedb.org/3/search/movie", params= {"api_key": self.api_key, "query": title, "year": year})
        if not response.json()["results"]:
            raise ValueError(f"{title} not found")
        return response.json()["results"][0]["id"]

    def get_genres(self):
        response = self.session.get("https://api.themoviedb.org/3/genre/movie/list", params = {"api_key": self.api_key})
        return response.json()["genres"]

    def get_recommendation(self, movie_id: str):
        response = self.session.get(f"https://api.themoviedb.org/3/movie/{movie_id}/recommendations", params = {"api_key": self.api_key})
        return response.json()

tmdb = TMDBCaller()