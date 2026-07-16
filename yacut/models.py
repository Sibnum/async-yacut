"""Модели базы данных для приложения YaCut.

Содержит модель URLMap для хранения соответствий между
оригинальными и короткими ссылками.
"""
from datetime import datetime

from yacut import db
from yacut.constants import MAX_FILENAME_LENGTH, MAX_ORIGINAL_LENGTH


class URLMap(db.Model):
    """Модель для хранения соответствий оригинальных и коротких ссылок."""

    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String(MAX_ORIGINAL_LENGTH), nullable=False)
    short = db.Column(db.String, nullable=False, unique=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    original_filename = db.Column(
        db.String(MAX_FILENAME_LENGTH), nullable=True
    )
