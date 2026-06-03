from backend.extensions import db

class Role(db.Model):
    __tablename__ = "role"

    id = db.Column(
        db.BigInteger,
        primary_key=True,
        autoincrement=True
    )
    role_name = db.Column(db.String(50), nullable=False)