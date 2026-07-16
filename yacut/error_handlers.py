"""Обработчики ошибок HTTP для приложения YaCut.

Содержит кастомные обработчики для ошибок NOT_FOUND и INTERNAL_SERVER_ERROR,
которые возвращают JSON для API-запросов и HTML-шаблон для веб-страниц.
"""
from http import HTTPStatus

from flask import jsonify, render_template, request

from yacut import app


def want_json():
    """Проверяет, ожидает ли клиент JSON-ответ."""
    return (
        request.accept_mimetypes.best_match(('application/json', 'text/html'))
        == 'application/json'
    )


def is_api_request():
    """Проверяет, является ли запрос API-вызовом."""
    return request.path.startswith('/api/')


@app.errorhandler(HTTPStatus.NOT_FOUND)
def not_found_error(error):
    """Обрабатывает ошибку 404 (ресурс не найден)."""
    if is_api_request() or want_json():
        return jsonify(
            message='Запрашиваемый ресурс не найден'
        ), HTTPStatus.NOT_FOUND
    return render_template(
        'errors.html',
        code=HTTPStatus.NOT_FOUND,
        description='Страница не найдена',
    ), HTTPStatus.NOT_FOUND


@app.errorhandler(HTTPStatus.INTERNAL_SERVER_ERROR)
def internal_error(error):
    """Обрабатывает ошибку 500 (внутренняя ошибка сервера)."""
    if is_api_request() or want_json():
        return jsonify(
            message='Внутренняя ошибка сервера'
        ), HTTPStatus.INTERNAL_SERVER_ERROR
    return render_template(
        'errors.html',
        code=HTTPStatus.INTERNAL_SERVER_ERROR,
        description='Внутренняя ошибка сервера. Попробуйте позже.',
    ), HTTPStatus.INTERNAL_SERVER_ERROR
