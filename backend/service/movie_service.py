from backend.models.movie import Movie
from backend.models.favorite import Favorite

from backend.extensions import db


def get_movie_list(
    page,
    size
):

    pagination = Movie.query.paginate(
        page=page,
        per_page=size,
        error_out=False
    )

    data = []

    for movie in pagination.items:

        data.append({
            "id":movie.id,
            "title":movie.title,
            "score":movie.score,
            "cover":movie.cover
        })

    return {
        "code":200,
        "total":pagination.total,
        "data":data
    }


def get_movie_detail(
    movie_id
):

    movie = Movie.query.get(
        movie_id
    )

    if not movie:

        return {
            "code":404
        }

    return {
        "code":200,
        "data":{
            "title":movie.title,
            "director":movie.director,
            "actors":movie.actors,
            "summary":movie.summary
        }
    }


def search_movies(
    keyword
):

    movies = Movie.query.filter(
        Movie.title.like(
            f"%{keyword}%"
        )
    ).all()

    result=[]

    for m in movies:

        result.append({
            "id":m.id,
            "title":m.title,
            "score":m.score
        })

    return {
        "code":200,
        "data":result
    }


def delete_movie(
    movie_id
):

    movie = Movie.query.get(
        movie_id
    )

    if movie:

        db.session.delete(movie)
        db.session.commit()

    return {
        "code":200
    }


def add_favorite(
    user_id,
    movie_id
):

    favorite = Favorite(
        user_id=user_id,
        movie_id=movie_id
    )

    db.session.add(
        favorite
    )

    db.session.commit()

    return {
        "code":200,
        "msg":"收藏成功"
    }


def get_favorite_movies(
    user_id
):

    favorites = Favorite.query.filter_by(
        user_id=user_id
    ).all()

    data=[]

    for f in favorites:

        movie = Movie.query.get(
            f.movie_id
        )

        if movie:

            data.append({
                "id":movie.id,
                "title":movie.title,
                "score":movie.score
            })

    return {
        "code":200,
        "data":data
    }