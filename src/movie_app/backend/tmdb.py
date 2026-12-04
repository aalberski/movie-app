import json
import requests
from dotenv import load_dotenv
import os
from rich import print

load_dotenv()
api_key = os.getenv("TMDB_API_KEY")

def get_request_token() -> str:
    response = requests.get("https://api.themoviedb.org/3/authentication/token/new", params = {"api_key": api_key})
    return response.json()["request_token"]

def create_session(request_token: str) -> str | None:
    response = requests.get("https://api.themoviedb.org/3/authentication/session/new", params = {"api_key": api_key, "request_token": request_token})
    if(response.json()["success"] == False):
        raise Error(response.json()["status_message"])
    return response.json()["session_id"]

def get_account(session_id) -> str | None:
    response = requests.get("https://api.themoviedb.org/3/account", params = {"api_key": api_key, "session_id": session_id})
    return response.json()["id"]

def get_movie(movie_id: str):
    response = requests.get(f"https://api.themoviedb.org/3/movie/{movie_id}", params = {"api_key": api_key})
    return response.json()

def search_movie(title: str, year: str) -> str | None:
    response = requests.get("https://api.themoviedb.org/3/search/movie", params= {"api_key": api_key, "query": title, "primary_release_year": year})
    if not response.json()["results"]:
        raise ValueError(f"{title} not found")
    return response.json()["results"][0]["id"]

def get_genres():
    response = requests.get("https://api.themoviedb.org/3/genre/movie/list", params = {"api_key": api_key})
    return response.json()["genres"]
