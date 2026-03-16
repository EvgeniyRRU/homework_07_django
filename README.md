# Awesome Site

Версия учебного проекта Django, подготовленная для production-окружения.

## Переменные окружения

Скопируйте `.env.example` в `.env` и при необходимости измените значения.

Обязательные или важные переменные:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `DATABASE_URL`
- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`

## Локальная разработка через Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

Адреса приложения:

- Приложение: http://localhost:8000/polls/
- Админка: http://localhost:8000/admin/

При запуске контейнера entrypoint автоматически применяет миграции и собирает статические файлы.

## Запуск management-команд

```bash
docker compose run --rm web python manage.py createsuperuser
docker compose run --rm web python manage.py test
```

## Примечания для production

По умолчанию образ запускает `gunicorn`:

```bash
docker build -t awesomesite .
docker run --rm -p 8000:8000 --env-file .env awesomesite
```

Для production как минимум задайте:

- `DJANGO_DEBUG=False`
- надежный `DJANGO_SECRET_KEY`
- корректный `DJANGO_ALLOWED_HOSTS`
- `DJANGO_SECURE_SSL_REDIRECT=True`, если приложение работает за HTTPS
- `DJANGO_CSRF_TRUSTED_ORIGINS` для вашего публичного домена
