from fetcher import fetcher
from parser import get_imdb_id, get_tmdb_id
import pandas as pd
import time
from tmdb import search_movie

df = pd.read_csv("./data/ratings.csv")

# x = Fetcher()
# test = x.fetch_soup("https://boxd.it/1W7A")
# print(get_tmdb_id(test))


for row in df.itertuples():
    title = row.Name
    year = row.Year
    uri = row[4]
    try:
        id = search_movie(title, year)
    except Exception as e:
        id = get_tmdb_id(fetcher.fetch_soup(uri))

    print(f"{title} id: {id}")

# x = fetcher.fetch_soup("https://letterboxd.com/aalberski/films/", 3)
# print(x)