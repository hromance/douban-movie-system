from backend.extensions import db

class Favorite(db.Model):

    __tablename__="favorite"

    id = db.Column(
        db.BigInteger,
        primary_key=True,
        autoincrement=True
    )

    user_id = db.Column(
        db.BigInteger
    )

    movie_id = db.Column(
        db.BigInteger
    )

    create_time = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )