import pandas as pd
from fastapi import APIRouter, UploadFile
from fastapi.responses import RedirectResponse

from ..config import LETTERBOXD_DB
from ..db import build_letterboxd_db

router = APIRouter(
    prefix="/letterboxd", 
    tags=["letterboxd"]
)

@router.post('/uploadLetterBoxd')
async def upload_letterboxd_file(file: UploadFile):
    df = pd.read_csv(file.file)
    build_letterboxd_db(df.head(5), LETTERBOXD_DB)
    return RedirectResponse("/", status_code=303)