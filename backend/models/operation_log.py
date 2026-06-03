from backend.extensions import db

class OperationLog(db.Model):
    __tablename__ = "operation_log"

    id = db.Column(
        db.BigInteger,
        primary_key=True,
        autoincrement=True
    )
    username = db.Column(db.String(50))
    operation = db.Column(db.String(200))
    create_time = db.Column(db.DateTime, server_default=db.func.now())