from bs4 import BeautifulSoup
from fetcher import fetcher, Fetcher
from parser import get_imdb_id, get_tmdb_id#, get_movies
import pandas as pd
import time
from tmdb import tmdb
import requests
from rich import print

# df = pd.read_csv("./data/ratings.csv")

# page = 1
# all_films = []

# x = fetcher.fetch_soup("https://letterboxd.com/aalberski/diary/films/page/2/")

# print(x)


# print(get_account_movies("0b634ef6296f3b585d59f468a1b51d47ed712345", "22435841", 1))
# x = tmdb.get_account_movies("0b634ef6296f3b585d59f468a1b51d47ed712345", "22435841")

# for a, b in x:
#     print(a)