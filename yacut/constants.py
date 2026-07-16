"""Константы приложения YaCut.

Содержит все настройки, вынесенные в отдельный модуль
для централизованного управления и переиспользования.
"""

MAX_LENGTH_LINK = 16
MIN_LENGTH_LINK = 1
DEFAULT_SHORT_ID_LENGTH = 6

MAX_ORIGINAL_LENGTH = 2048
MAX_FILENAME_LENGTH = 255

RESERVED_SHORT_NAMES = ('files', 'api', 'admin')

ALLOWED_EXTENSIONS = ['jpg', 'jpeg', 'png', 'gif', 'bmp']

YANDEX_DISK_UPLOAD_URL = (
    'https://cloud-api.yandex.net/v1/disk/resources/upload'
)
YANDEX_DISK_DOWNLOAD_URL = (
    'https://cloud-api.yandex.net/v1/disk/resources/download'
)