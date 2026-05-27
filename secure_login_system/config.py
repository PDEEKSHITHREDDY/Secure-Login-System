import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "super_secret_key"

    SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SECURE = False
    REMEMBER_COOKIE_HTTPONLY = True

    PERMANENT_SESSION_LIFETIME = 1800