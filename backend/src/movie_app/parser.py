import re
from bs4 import BeautifulSoup
import pandas as pd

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

# # Get movies from a user's film list
# def get_movies(soup: BeautifulSoup):
#     pattern = re.compile(r"^(.*) \((\d{4})\)$")
#     movies = []

#     for li in soup.select("li.griditem"):
#         comp = li.select_one("div.react-component")
#         if comp is None:
#             continue
            
#         m = pattern.match(comp["data-item-full-display-name"])
#         if m is None:
#             continue
        
#         title, year = m.groups()
        
#         url = f"https://letterboxd.com{comp["data-item-link"]}"

#         rating = None
#         rating_tag = li.select_one("span.rating")
#         if rating_tag:
#             for cls in rating_tag.get("class", []):
#                 if cls.startswith("rated-"):
#                     rating = int(cls.split("-")[1])/2
#                     break

        
#         movies.append([title, year, url, rating])

#     return movies
