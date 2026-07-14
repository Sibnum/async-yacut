# YaCut — сервис сокращения ссылок

**YaCut** — это веб-приложение на Flask для создания коротких ссылок с возможностью загрузки файлов на Яндекс.Диск и автоматической генерацией коротких ссылок на них.

## Возможности

- **Сокращение ссылок** — создание коротких URL через веб-форму или REST API.
- **Кастомные идентификаторы** — возможность задать свой вариант короткой ссылки (латиница и цифры, до 16 символов).
- **Автогенерация** — если кастомный ID не указан, генерируется уникальный 6-символьный идентификатор.
- **Загрузка файлов на Яндекс.Диск** — асинхронная загрузка изображений (jpg, jpeg, png, gif, bmp) с автоматическим созданием коротких ссылок.
- **Редирект** — переход по короткой ссылке с HTTP-кодом 302.
- **REST API** — два эндпоинта для программного взаимодействия.
- **Умная обработка ошибок** — для API-запросов возвращается JSON, для веб-запросов — HTML-шаблон.

## Стек технологий

| Компонент | Технология |
|---|---|
| Веб-фреймворк | Flask 3.0 |
| База данных | SQLAlchemy + SQLite |
| Миграции | Alembic / Flask-Migrate |
| Формы | WTForms / Flask-WTF |
| Асинхронность | aiohttp + asyncio |
| Шаблоны | Jinja2 + Bootstrap |
| Тестирование | pytest (35 тестов) |
| Линтер | Flake8 |

## Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone <url-репозитория>
cd yacut
```

### 2. Создать и активировать виртуальное окружение

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**

```bash
python -m venv venv
source venv/Scripts/activate
```

### 3. Установить зависимости

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Настроить переменные окружения

Создайте файл `.env` в корне проекта (см. [`.env.example`](.env.example)):

```ini
FLASK_APP=yacut
FLASK_DEBUG=True
DATABASE_URI=sqlite:///db.sqlite3
SECRET_KEY=your-secret-key-here

DISK_TOKEN=your-yandex-disk-oauth-token
```

> **Примечание:** `DISK_TOKEN` требуется только для функции загрузки файлов на Яндекс.Диск. Для базового сокращения ссылок его можно не указывать.

### 5. Применить миграции

```bash
flask db upgrade
```

### 6. Запустить приложение

```bash
flask run
```

## Использование

### Веб-интерфейс

| Маршрут | Описание |
|---|---|
| `GET /` | Главная страница с формой создания короткой ссылки |
| `POST /` | Создание короткой ссылки из формы |
| `GET /files` | Страница загрузки файлов на Яндекс.Диск |
| `POST /files` | Загрузка файлов и получение коротких ссылок |
| `GET /<short>` | Редирект по короткой ссылке на оригинальный URL |

### REST API

#### Создать короткую ссылку

```http
POST /api/id/
Content-Type: application/json

{
    "url": "https://example.com/very-long-url",
    "custom_id": "my-link"  // опционально
}
```

**Успешный ответ (201):**

```json
{
    "url": "https://example.com/very-long-url",
    "short_link": "http://127.0.0.1:5000/my-link"
}
```

#### Получить оригинальную ссылку

```http
GET /api/id/my-link/
```

**Успешный ответ (200):**

```json
{
    "url": "https://example.com/very-long-url"
}
```

Полная спецификация API доступна в файле [`openapi.yml`](openapi.yml).

## Тестирование

Проект покрыт 35 тестами. Для запуска:

```bash
pytest tests/ -v
```

## Структура проекта

```
yacut/
├── migrations/          # Миграции Alembic
├── postman_collection/  # Коллекция для Postman
├── tests/               # Пакет с тестами
├── yacut/               # Основной пакет приложения
│   ├── __init__.py      # Фабрика приложения
│   ├── api_views.py     # API-эндпоинты
│   ├── error_handlers.py# Обработчики ошибок
│   ├── forms.py         # WTForms-формы
│   ├── models.py        # Модели SQLAlchemy
│   ├── utils.py         # Утилиты (генерация ID, загрузка на Я.Диск)
│   ├── views.py         # View-функции (контроллеры)
│   ├── static/          # Статические файлы (CSS, JS, изображения)
│   └── templates/       # HTML-шаблоны Jinja2
├── .env.example         # Пример файла с переменными окружения
├── .flake8              # Конфигурация Flake8
├── openapi.yml          # Спецификация OpenAPI
├── pytest.ini           # Конфигурация pytest
├── requirements.txt     # Зависимости проекта
├── settings.py          # Конфигурация Flask
└── readme.md            # Этот файл
```

## Автор

**Игорь Зинченко** — [GitHub](https://github.com/Sibnum)

## Лицензия

Проект распространяется под лицензией MIT. Подробнее — в файле [LICENSE](LICENSE).
