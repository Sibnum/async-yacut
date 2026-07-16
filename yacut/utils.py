"""Вспомогательные утилиты для приложения YaCut.

Содержит функции для генерации коротких идентификаторов
и асинхронной загрузки файлов на Яндекс.Диск.
"""
import secrets
import string

import aiohttp

from yacut import app, db
from yacut.constants import DEFAULT_SHORT_ID_LENGTH
from yacut.constants import YANDEX_DISK_DOWNLOAD_URL, YANDEX_DISK_UPLOAD_URL
from yacut.models import URLMap


def get_unique_short_id(length=DEFAULT_SHORT_ID_LENGTH):
    """Генерирует уникальный короткий идентификатор заданной длины."""
    characters = string.ascii_letters + string.digits
    return ''.join(secrets.choice(characters) for _ in range(length))


async def upload_to_yandex_disk(file):
    """Загружает файлы на Я.Диск и возвращает прямую ссылку."""
    token = app.config['DISK_TOKEN']
    headers = {'Authorization': f'OAuth {token}'}

    params = {
        'path': f'/{file.filename}',
        'overwrite': 'true',
    }

    async with aiohttp.ClientSession() as session:
        async with session.get(
            YANDEX_DISK_UPLOAD_URL,
            headers=headers,
            params=params,
        ) as response:
            response.raise_for_status()
            data = await response.json()
            upload_url = data['href']

        file_data = file.stream.read()
        async with session.put(upload_url, data=file_data) as response:
            response.raise_for_status()

        async with session.get(
            YANDEX_DISK_DOWNLOAD_URL,
            headers=headers,
            params={'path': f'/{file.filename}'},
        ) as response:
            response.raise_for_status()
            data = await response.json()
            return data['href']


def create_url_map(original, short, original_filename=None, commit=True):
    """Создаёт и опционально коммитит в БД запись URLMap.

    Параметры:
        original — оригинальный URL.
        short — короткий идентификатор.
        original_filename — оригинальное имя файла (опционально).
        commit — если True (по умолчанию), выполняет db.session.commit().

    Возвращает:
        Созданный экземпляр URLMap.
    """
    url_map = URLMap(
        original=original,
        short=short,
        original_filename=original_filename,
    )
    db.session.add(url_map)
    if commit:
        db.session.commit()
    return url_map
