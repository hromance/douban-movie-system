import pandas as pd
from backend.models.movie import Movie

def score_distribution():
    movies = Movie.query.all()
    df = pd.DataFrame([{
        "title":m.title,
        "score":m.score
    } for m in movies])

    bins = [0, 5, 6, 7, 8, 9, 10]
    df['range'] = pd.cut(df['score'], bins)
    dist = df.groupby('range').size().to_dict()

    return {
        "code":200,
        "data":dist
    }

def year_distribution():

    movies = Movie.query.all()

    result = {}

    for movie in movies:

        if not movie.movie_year:
            continue

        year = movie.movie_year

        if year not in result:
            result[year] = 0

        result[year] += 1

    return {
        "code": 200,
        "data": result
    }

def category_distribution():

    movies = Movie.query.all()

    result = {}

    for movie in movies:

        if not movie.category:
            continue

        types = movie.category.split('/')

        for t in types:

            t = t.strip()

            if t not in result:
                result[t] = 0

            result[t] += 1

    return {
        "code":200,
        "data":result
    }
def region_distribution():

    movies = Movie.query.all()

    result = {}

    for movie in movies:

        if not movie.region:
            continue

        region = movie.region

        if region not in result:
            result[region] = 0

        result[region] += 1

    return {
        "code":200,
        "data":result
    }
def top_movies():

    movies = Movie.query.order_by(
        Movie.score.desc()
    ).limit(20).all()

    data = []

    for m in movies:

        data.append({
            "title":m.title,
            "score":float(m.score)
        })

    return {
        "code":200,
        "data":data
    }