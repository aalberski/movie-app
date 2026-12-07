import pandas as pd
from fastapi import APIRouter, UploadFile
from fastapi.responses import RedirectResponse
from ..db import MovieDatabase
import time
import random

from ..config import MOVIE_DB

router = APIRouter(
    prefix="/letterboxd", 
    tags=["letterboxd"]
)

@router.post('/uploadCSV')
async def upload_letterboxd_file(file: UploadFile):
    df = pd.read_csv(file.file)
    MovieDatabase.add_movies(df.head(10))
    return RedirectResponse("/", status_code=303)   