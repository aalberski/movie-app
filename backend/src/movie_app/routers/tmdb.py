from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from ..config import CALLBACK_URL, MOVIE_DB
from ..db import MovieDatabase
from ..tmdb import tmdb

router = APIRouter(
    prefix="/tmdb", 
    tags=["tmdb"]
)

@router.get('/getToken')
async def get_tmdb_token() -> str:
    token = tmdb.get_request_token()
    return RedirectResponse(f"https://www.themoviedb.org/authenticate/{token}?redirect_to={CALLBACK_URL}")

@router.get('/callback')
async def tmdb_callback(request_token: str, approved: bool = False):
    if not approved:
        return RedirectResponse("/import?error=tmdbdenied", status_code=303)
    session_id = tmdb.create_session(request_token)

    response = RedirectResponse("/import", status_code=303)
    response.set_cookie("tmdb_session_id", session_id, httponly=True, samesite="lax")
    return response

@router.get('/status')
async def tmdb_status(request: Request):
    return {"connected": request.cookies.get("tmdb_session_id") is not None}


@router.post('/syncTMDB')
async def sync_tmdb_account(request: Request):
    session_id = request.cookies.get("tmdb_session_id")
    account_id = tmdb.get_account(session_id)
    movies = tmdb.get_account_movies(session_id, account_id)
    MovieDatabase.sync_movies(movies)
    return RedirectResponse("/", status_code=303)

@router.get('/movie/{movie_id}')
async def get_movie(movie_id: str):
    movie = tmdb.get_movie(movie_id)
    return movie

@router.get('/recommendation/{movie_id}')
async def get_tmdb_recommendation(movie_id: str):
    movie_recommendations = tmdb.get_recommendation(movie_id)
    return movie_recommendations