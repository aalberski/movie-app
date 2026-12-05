from bs4 import BeautifulSoup
from fetcher import fetcher, Fetcher
from parser import get_imdb_id, get_tmdb_id#, get_movies
import pandas as pd
import time
from tmdb import search_movie
import requests

df = pd.read_csv("./data/ratings.csv")

page = 1
all_films = []

x = fetcher.fetch_soup("https://letterboxd.com/aalberski/diary/films/page/2/")

print(x)