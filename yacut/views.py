"""View-функции (контроллеры) для приложения YaCut.

Содержит обработчики маршрутов:
    - / — главная страница с формой создания короткой ссылки.
    - /files — страница загрузки файлов на Яндекс.Диск.
    - /<short> — редирект по короткой ссылке на оригинальный URL.
"""
import asyncio

from flask import render_template, flash, abort, redirect
from http import HTTPStatus

from yacut.forms import MainPageForm, UploadPageForm
from yacut.models import URLMap
from yacut.utils import get_unique_short_id, upload_to_yandex_disk
from yacut import app, db


@app.route('/', methods=['GET', 'POST'])
def index_view():
    """Обрабатывает отображение главной страницы с созданием короткой ссылки."""
    form = MainPageForm()
    if form.validate_on_submit():
        short = form.custom_id.data or get_unique_short_id()
        if URLMap.query.filter_by(short=short).first() is not None:
            flash('Предложенный вариант короткой ссылки уже существует.')
            return render_template('index.html', form=form)
        url_map = URLMap(original=form.original_link.data, short=short)
        db.session.add(url_map)
        db.session.commit()
        return render_template('index.html', form=form, url_map=url_map)
    return render_template('index.html', form=form)


@app.route('/files', methods=['GET', 'POST'])
async def files_upload_view():
    """Страница загрузки файлов на Яндекс.Диск."""
    form = UploadPageForm()
    upload_results = []
    if form.validate_on_submit():
        tasks = [upload_to_yandex_disk(file) for file in form.files.data]
        disk_urls = await asyncio.gather(*tasks)

        for file, disk_url in zip(form.files.data, disk_urls):
            short = get_unique_short_id()
            url_map = URLMap(
                original=disk_url,
                short=short,
                original_filename=file.filename,
            )
            db.session.add(url_map)
            upload_results.append(
                {
                    'filename': file.filename,
                    'short': short,
                    'url_map': url_map
                }
            )
        db.session.commit()
        return render_template('files.html', form=form, results=upload_results)
    return render_template('files.html', form=form)


@app.route('/<string:short>')
def redirect_view(short):
    """Перенаправляет по короткой ссылке на оригинальный URL."""
    url_map = URLMap.query.filter_by(short=short).first()
    if url_map is None:
        abort(HTTPStatus.NOT_FOUND)
    return redirect(url_map.original, code=HTTPStatus.FOUND)
