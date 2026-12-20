# AGENTS.md

Стек: Python 3.13, Django 6.1.3, PostgreSQL 19, Docker Compose, Bootstrap 5.3.3.

Команды:

```bash
docker compose up -d
docker compose run --rm backup
docker compose down
docker compose up -d db
docker compose run --rm restore
docker compose up -d
docker buildx build --platform linux/amd64 -t lena512/mispisit-lab1:0.0.9 --push .
```

Проверка: следуйте `docs/testing.md`; локально запускайте `docker compose run --rm test`.

Структура: `core/` — модели и представления, `templates/` и `static/` — интерфейс, `core/migrations/` — миграции, `docs/`, `reports/` и `screenshots/` — документация и учебные материалы.

Правила:

- структуру базы меняют только новой миграцией, старые миграции не правят;
- опубликованные теги образов не перезаписывают;
- настоящие production-секреты и папку `backup` в репозиторий не добавляют; значения Compose по умолчанию являются публичными локальными демонстрационными данными;
- на главной и в интерфейсе версия совпадает с тегом образа;
- после изменения кода проходят сценарий `docs/testing.md`;
- документацию и скриншоты обновляют в той же ветке и Pull Request.
