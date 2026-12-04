import pandas as pd
from fastapi import APIRouter, UploadFile
from fastapi.responses import RedirectResponse
from ..db import add_movie
import time
import random

from ..config import MOVIE_DB

router = APIRouter(
    prefix="/letterboxd", 
    tags=["letterboxd"]
)

@router.post('/uploadLetterBoxd')
async def upload_letterboxd_file(file: UploadFile):
    df = pd.read_csv(file.file)
    return RedirectResponse("/", status_code=303)   