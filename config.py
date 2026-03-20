import os

class Config:
    SECRET_KEY = "supersecretkey"
    SQLALCHEMY_DATABASE_URI = "sqlite:///users.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = "uploads"
    BEFORE_FOLDER = "data/raw/before"
    AFTER_FOLDER = "data/raw/after"
    OUTPUT_FOLDER = "output/images"