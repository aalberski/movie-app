import re
from bs4 import BeautifulSoup

def get_imdb_id(soup: BeautifulSoup) -> str:
    link = soup.find("a", attrs={"data-track-action": "IMDb"})
    if link is None or not link.get("href"):
        raise ValueError(f"No IMDb link found")

    match = re.search(r"title/(tt\d+)", link["href"])
    return match.group(1) if match else None

def get_tmdb_id(soup: BeautifulSoup) -> str:
    link = soup.find("a", attrs={"data-track-action": "TMDB"})
    if link is None or not link.get("href"):
        raise ValueError(f"No TMDB link found")

    match = re.search(r"(\d+)", link["href"])
    return match.group(1) if match else None