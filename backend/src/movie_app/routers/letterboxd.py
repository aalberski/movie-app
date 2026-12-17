import pandas as pd
from fastapi import APIRouter, UploadFile
from ..db import MovieDatabase

router = APIRouter(
    prefix="/letterboxd", 
    tags=["letterboxd"]
)

@router.post('/uploadCSV')
async def upload_letterboxd_file(file: UploadFile):
    df = pd.read_csv(file.file)
    failed = MovieDatabase.add_movies(df)
    return {"failed": failed}