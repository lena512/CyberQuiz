# Разработка

## Сборка и запуск

```bash
docker compose run --rm test
docker compose run --rm app python manage.py check
docker compose run --rm app python manage.py makemigrations --check --dry-run
docker compose up -d
docker compose logs -f app
docker build -t lena512/mispisit-lab1:0.0.9 .
```

## Структура

`core/` содержит модели, представления и миграции; `templates/core/` — страницы; `static/` — стили и библиотеки; `docs/`, `reports/` и `screenshots/` — материалы проекта, исключённые из образа.

Для локального запуска установите переменные через `.env` по README. Не используйте постоянный Django `SECRET_KEY` в репозитории. Контейнер приложения запускается от непривилегированного пользователя; статические файлы собираются в образ и обслуживаются WhiteNoise при `DEBUG=False`.

## Правила веток и изменения

- Релизные изменения вливаются в `main` через Pull Request; функция или исправление могут иметь ветку `feature/<name>`.
- Новая структура базы описывается новой миграцией; прежние миграции не изменяются.
- Docker-теги не перезаписываются.
- Изменения проходят Pull Request с проверками и обновлением документации.
- Ошибки фиксируются через Issue и описываются шагами воспроизведения.

## Задачи развития

- https://github.com/lena512/CyberQuiz/issues/7
- https://github.com/lena512/CyberQuiz/issues/8
- https://github.com/lena512/CyberQuiz/issues/9
