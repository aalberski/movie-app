import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

WORKERS_LIMIT = 30
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.getenv("MOVIE_APP_DATA_DIR", PROJECT_ROOT / "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)

MOVIE_DB = DATA_DIR / "movie.db"

CALLBACK_URL = os.getenv("CALLBACK_URL")
TMDB_API_KEY = os.getenv("TMDB_API_KEY")
