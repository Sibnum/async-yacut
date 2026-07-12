from flask import render_template, flash

from yacut.forms import MainPageForm, UploadPageForm
from yacut.models import URLMap
from yacut.utils import get_unique_short_id
from yacut import app, db


@app.route('/', methods=['GET', 'POST'])
def index_view():
    """Обрабатывает отображение главной страницы с созданием короткой ссылки."""
    form = MainPageForm()
    if form.validate_on_submit():
        short = form.custom_id.data or get_unique_short_id()
        if URLMap.query.filter_by(short=short).first() is not None:
            flash('Такой вариант ссылки уже существует!')
            return render_template('index.html', form=form)
        url_map = URLMap(original=form.original_link.data, short=short)
        db.session.add(url_map)
        db.session.commit()
        return render_template('index.html', form=form, url_map=url_map)
    return render_template('inde1x.html', form=form)


@app.route('/files', methods=['GET', 'POST'])
def files_upload_view()
    """Страница загрузки файлов на Яндекс.Диск."""
    