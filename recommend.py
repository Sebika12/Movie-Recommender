import pandas as pd
import requests
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

API_KEY = "2c49ca6dd5573aa9ca32d1de2ae5f2e1"  # 👈 paste your key here

movies = pd.read_csv("tmdb_5000_movies.csv")
movies = movies[['title', 'overview', 'genres']]
movies.fillna('', inplace=True)

movies['overview'] = movies['overview'].str.lower()
movies['genres'] = movies['genres'].str.lower()

movies['combined'] = movies['overview'] + " " + movies['genres']

cv = CountVectorizer(stop_words='english')
matrix = cv.fit_transform(movies['combined'])

similarity = cosine_similarity(matrix)


# 🎬 Get movie poster from TMDB
def get_poster(movie_title):
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_title}"
        response = requests.get(url)
        data = response.json()

        if data['results']:
            poster_path = data['results'][0]['poster_path']
            if poster_path:
                return "https://image.tmdb.org/t/p/w500" + poster_path

        return "https://via.placeholder.com/200x300?text=No+Image"

    except:
        return "https://via.placeholder.com/200x300?text=No+Image"


def recommend(movie_name):
    movie_name = movie_name.lower()

    matches = movies[movies['title'].str.lower().str.contains(movie_name)]

    if matches.empty:
        return []

    index = matches.index[0]
    distances = similarity[index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    results = []

    for i in movie_list:
        title = movies.iloc[i[0]].title
        poster = get_poster(title)

        results.append({
            "title": title,
            "poster": poster
        })

    return results