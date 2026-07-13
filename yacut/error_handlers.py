from http import HTTPStatus

from flask import render_template

from yacut import app


@app.errorhandler(HTTPStatus.NOT_FOUND)
def not_found_error(error):
    """Обработчик ошибки 404 — страница не найдена."""
    return render_template(
        'errors.html',
        code=HTTPStatus.NOT_FOUND,
        description=error.description,
    ), HTTPStatus.NOT_FOUND


@app.errorhandler(HTTPStatus.INTERNAL_SERVER_ERROR)
def internal_error(error):
    """Обработчик ошибки 500 — внутренняя ошибка сервера."""
    return render_template(
        'errors.html',
        code=HTTPStatus.INTERNAL_SERVER_ERROR,
        description=error.description,
    ), HTTPStatus.INTERNAL_SERVER_ERROR
