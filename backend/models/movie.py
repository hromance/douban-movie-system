from backend.extensions import db

class Movie(db.Model):
    __tablename__ = "movie"

    id = db.Column(
        db.BigInteger,
        primary_key=True,
        autoincrement=True
    )
    douban_id = db.Column(db.String(50), unique=True)
    title = db.Column(db.String(200))
    score = db.Column(db.Float)
    director = db.Column(db.String(200))
    actors = db.Column(db.Text)
    region = db.Column(db.String(50))
    movie_year = db.Column(db.String(10))
    category = db.Column(db.String(100))
    cover = db.Column(db.String(500))
    summary = db.Column(db.Text)
    create_time = db.Column(db.DateTime, server_default=db.func.now())