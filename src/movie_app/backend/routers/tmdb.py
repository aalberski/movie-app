from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from ..config import CALLBACK_URL, MOVIE_DB
from ..db import build_tmdb_db
from ..tmdb import get_request_token, create_session, get_account

router = APIRouter(
    prefix="/tmdb", 
    tags=["tmdb"]
)

@router.get('/getToken')
async def get_tmdb_token() -> str:
    token = get_request_token()
    return RedirectResponse(f"https://www.themoviedb.org/authenticate/{token}?redirect_to={CALLBACK_URL}")

@router.get('/Callback')
async def tmdb_callback(request_token: str, approved: bool = False):
    if not approved:
        return RedirectResponse("/?error=tmdbdenied", status_code=303)
    session_id = create_session(request_token)

    response = RedirectResponse("/", status_code=303)
    response.set_cookie("tmdb_session_id", session_id, httponly=True, samesite="lax")
    return response

@router.get('/syncTMDB')
async def sync_tmdb_account(request: Request):
    session_id = request.cookies.get("tmdb_session_id")
    account_id = get_account(session_id)
    # build_tmdb_db(account_id, session_id, MOVIE_DB)
    print(f"session: {session_id}")
    print(f"account: {account_id}")
    return RedirectResponse("/", status_code=303)