# Разработка

## Сборка и запуск

```bash
docker compose up -d
docker compose logs -f app
docker build -t lena512/mispisit-lab1:0.0.7-r1 .
```

Для локальных Django-команд можно использовать образ приложения:

```bash
docker compose run --rm app python manage.py test
docker compose run --rm app python manage.py makemigrations --check --dry-run
```

## Структура

`core/` содержит модели, представления и миграции; `templates/core/` — страницы; `static/` — стили и библиотеки; `Documentation/` — документация, скриншоты и отчёты.

## Правила веток и изменения

- Ветка выпуска имеет имя `lab7`; функция или исправление могут иметь ветку `feature/<name>`.
- Новая структура базы описывается новой миграцией; прежние миграции не изменяются.
- Docker-теги не перезаписываются.
- Изменения проходят Pull Request с проверками и обновлением документации.
- Ошибки фиксируются через Issue и описываются шагами воспроизведения.

## Задачи развития

- https://github.com/lena512/CyberQuiz/issues/7
- https://github.com/lena512/CyberQuiz/issues/8
- https://github.com/lena512/CyberQuiz/issues/9
