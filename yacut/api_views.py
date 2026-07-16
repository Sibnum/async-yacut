"""API-эндпоинты для сервиса YaCut.

Содержит два эндпоинта:
    - POST /api/id/ — создание короткой ссылки.
    - GET /api/id/<short_id>/ — получение оригинальной ссылки по короткому ID.
"""

from http import HTTPStatus

from flask import jsonify, request

from yacut import app, db
from yacut.models import URLMap
from yacut.utils import get_unique_short_id


@app.route('/api/id/', methods=('POST',))
def create_short_link():
    """Создаёт короткую ссылку через API."""
    request_body = request.get_json(silent=True)
    if request_body is None:
        return (
            jsonify(message='Отсутствует тело запроса'),
            HTTPStatus.BAD_REQUEST
        )

    url = request_body.get('url')
    if not url:
        return jsonify(
            message='"url" является обязательным полем!'
        ), HTTPStatus.BAD_REQUEST

    custom_id = request_body.get('custom_id')

    if not custom_id:
        short = get_unique_short_id()
    else:
        if (
            not custom_id.isascii()
            or not custom_id.isalnum()
            or len(custom_id) > 16
        ):
            return jsonify(
                message='Указано недопустимое имя для короткой ссылки'
            ), HTTPStatus.BAD_REQUEST

        if URLMap.query.filter_by(short=custom_id).first() is not None:
            return jsonify(
                message='Предложенный вариант короткой ссылки уже существует.'
            ), HTTPStatus.BAD_REQUEST

        short = custom_id

    url_map = URLMap(original=url, short=short)
    db.session.add(url_map)
    db.session.commit()

    short_link = f'{request.host_url}{short}'
    return jsonify(
        url=url, short_link=short_link
    ), HTTPStatus.CREATED


@app.route('/api/id/<string:short_id>/', methods=('GET',))
def get_original_link(short_id):
    """Возвращает оригинальную ссылку по короткому ID."""
    url_map = URLMap.query.filter_by(short=short_id).first()
    if url_map is None:
        return jsonify(
            message='Указанный id не найден'
        ), HTTPStatus.NOT_FOUND

    return jsonify(url=url_map.original), HTTPStatus.OK
