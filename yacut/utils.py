"""Вспомогательные утилиты для приложения YaCut.

Содержит функции для генерации коротких идентификаторов
и асинхронной загрузки файлов на Яндекс.Диск.
"""
import secrets
import string

import aiohttp

from yacut import app


def get_unique_short_id(length=6):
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
            'https://cloud-api.yandex.net/v1/disk/resources/upload',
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
            'https://cloud-api.yandex.net/v1/disk/resources/download',
            headers=headers,
            params={'path': f'/{file.filename}'},
        ) as response:
            response.raise_for_status()
            data = await response.json()
            return data['href']
