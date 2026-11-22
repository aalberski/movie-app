import pandas as pd
from fastapi import APIRouter, UploadFile
from fastapi.responses import RedirectResponse
from ..db import update_elo, get_pair, movie_leaderboard
from ..config import MOVIE_DB

router = APIRouter(
    prefix="/ranker", 
    tags=["ranker"]
)

@router.get('/pair')
def fetch_pair():
    return get_pair(MOVIE_DB)

@router.post('/vote')
def vote_pair(winner: int, loser: int):
    update_elo(MOVIE_DB, winner, loser)
    return {'Winner: ' + str(winner)}

@router.get('/leaderboard')
def get_leaderboard():
    return movie_leaderboard(MOVIE_DB)