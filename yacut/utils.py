import secrets
import string
import requests

from yacut import app


def get_unique_short_id(length=6):
    """Генерирует уникальный короткий идентификатор заданной длины."""
    characters = string.ascii_letters + string.digits
    return ''.join(secrets.choice(characters) for _ in range(length))


def upload_to_yandex_disk(file):
    """Загружает файлы на Я.Диск и возвращает прямую ссылку."""
    token = app.config['DISK_TOKEN']
    headers = {'Authorization': f'OAuth {token}'}

    params = {
        'path': f'/{file.filename}',
        'overwrite': 'true',
    }
    response = requests.get(
        'https://cloud-api.yandex.net/v1/disk/resources/upload',
        headers=headers,
        params=params,
    )
    response.raise_for_status()
    upload_url = response.json()['href']

    requests.put(upload_url, files={'file': file})

    response = requests.get(
        'https://cloud-api.yandex.net/v1/disk/resources/download',
        headers=headers,
        params={'path': f'/{file.filename}'},
    )
    response.raise_for_status()
    download_url = response.json()['href']
    return download_url
