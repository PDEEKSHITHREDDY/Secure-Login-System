from flask_login import UserMixin
from datetime import datetime

from utils.database import db

class User(UserMixin, db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    last_login = db.Column(db.DateTime)

    twofa_secret = db.Column(db.String(100))

    is_2fa_enabled = db.Column(
        db.Boolean,
        default=False
    )