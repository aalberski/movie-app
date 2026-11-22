import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = Path(os.getenv("MOVIE_APP_DATA_DIR", PROJECT_ROOT / "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)

LETTERBOXD_DB = DATA_DIR / "letterboxd.db"
TMDB_DB = DATA_DIR / "tmdb.db"
MOVIE_DB = DATA_DIR / "movie.db"

FRONTEND = Path(__file__).parent.parent / "frontend"
CALLBACK_URL = os.getenv("CALLBACK_URL")