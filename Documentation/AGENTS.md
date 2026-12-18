# AGENTS.md

Стек: Python 3.13, Django 6.1.3, PostgreSQL 16, Docker Compose, Bootstrap 5.3.3.

Команды:

```bash
docker compose up -d
docker compose run --rm backup
docker compose down -v
docker compose up -d db
docker compose run --rm restore
docker compose up -d
docker buildx build --platform linux/amd64 -t lena512/mispisit-lab1:0.0.7-r1 --push .
```

Проверка: следуйте `Documentation/docs/testing.md`; локально запускайте `python manage.py test`.

Структура: `core/` — модели и представления, `templates/` и `static/` — интерфейс, `core/migrations/` — миграции, `Documentation/` — отчёты, скриншоты и документация проекта.

Правила:

- структуру базы меняют только новой миграцией, старые миграции не правят;
- опубликованные теги образов не перезаписывают;
- папку `backup` и пароли в репозиторий не добавляют;
- на главной и в интерфейсе версия совпадает с тегом образа;
- после изменения кода проходят сценарий `Documentation/docs/testing.md`;
- документацию и скриншоты обновляют в той же ветке и Pull Request.
