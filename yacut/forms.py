"""WTForms-формы для приложения YaCut.

Содержит формы главной страницы (создание короткой ссылки)
и страницы загрузки файлов на Яндекс.Диск.
"""
from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, MultipleFileField
from wtforms import StringField, SubmitField, URLField
from wtforms.validators import (InputRequired, Length, Optional, Regexp,
                                ValidationError)

from yacut.constants import (ALLOWED_EXTENSIONS, MAX_LENGTH_LINK,
                             MAX_ORIGINAL_LENGTH, MIN_LENGTH_LINK,
                             RESERVED_SHORT_NAMES)


class MainPageForm(FlaskForm):
    """Описывает форму главной страницы."""

    original_link = URLField(
        'Добавьте ссылку',
        validators=[Length(1, MAX_ORIGINAL_LENGTH), Optional()]
    )
    custom_id = StringField(
        'Ваша короткая ссылка',
        validators=[
            Length(MIN_LENGTH_LINK, MAX_LENGTH_LINK),
            Optional(),
            Regexp(
                r'^[A-Za-z0-9]+$',
                message='Допустимы только латинские буквы и цифры'
            )
        ]
    )
    submit = SubmitField('Создать')

    def validate_custom_id(self, field):
        """Проверяет зарезервированные имена."""
        if field.data and field.data.lower() in RESERVED_SHORT_NAMES:
            raise ValidationError(
                'Предложенный вариант короткой ссылки уже существует.'
            )


class UploadPageForm(FlaskForm):
    """Описывает форму загрузки файлов."""

    files = MultipleFileField(
        validators=[
            InputRequired(message='Выберите хотя бы один файл!'),
            FileAllowed(
                ALLOWED_EXTENSIONS,
                message=(
                    'Выберите файлы с расширением '
                    '.jpg, .jpeg, .png, .gif или .bmp'
                )
            )
        ]
    )
    submit = SubmitField('Добавить')