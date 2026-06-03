import pandas as pd
from backend.models.movie import Movie

def export_movies_excel(file_path="movies.xlsx"):
    movies = Movie.query.all()
    data = [{
        "title":m.title,
        "score":m.score,
        "director":m.director,
        "actors":m.actors,
        "year":m.movie_year,
        "category":m.category,
        "region":m.region
    } for m in movies]

    df = pd.DataFrame(data)
    df.to_excel(file_path, index=False)
    return file_path