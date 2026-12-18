# CyberQuiz

CyberQuiz — корпоративная обучающая платформа для изучения основ информационной безопасности и проверки знаний сотрудников.

## Функции

- Изучение пяти тем курса с примерами.
- Прохождение теста из пяти вопросов с указанием подразделения сотрудника.
- Просмотр журнала попыток, карточки результата, разбора ответов и фильтрации по статусу прохождения.
- Просмотр и сохранение событий о завершённых тестированиях.

## Правила

- Тест отправляется только после ответа на все пять вопросов.
- Подразделение обязательно и ограничено 100 символами.
- Для зачёта нужно минимум три правильных ответа.
- Каждая попытка сохраняется отдельно вместе с ответами и событием.
- Новые пользователи, роли и внешняя регистрация в этой версии не предусмотрены.

## Быстрая установка

Репозиторий: https://github.com/lena512/CyberQuiz

Ветка: `lab7`

Pull Request: https://github.com/lena512/CyberQuiz/pull/11

Образ: `lena512/mispisit-lab1:0.0.7-r1` (версия приложения 0.0.7)

Адрес: http://localhost:8080

Чтобы запустить приложение, не скачивая репозиторий с отчётами и скриншотами, скачайте только Compose-файл: он сам загрузит готовый образ `0.0.7-r1` и PostgreSQL.

Linux / macOS:

```bash
mkdir -p CyberQuiz && cd CyberQuiz
curl -fL -o docker-compose.yml https://raw.githubusercontent.com/lena512/CyberQuiz/lab7/docker-compose.yml
docker compose pull
docker compose up -d
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force CyberQuiz
Set-Location CyberQuiz
Invoke-WebRequest -UseBasicParsing -Uri https://raw.githubusercontent.com/lena512/CyberQuiz/lab7/docker-compose.yml -OutFile docker-compose.yml
docker compose pull
docker compose up -d
```

На главной странице должна отобразиться версия приложения `0.0.7`.
Материалы лабораторных работ, отчёты и скриншоты находятся в `Documentation/` и исключены из Docker build context.

## Стек и компоненты

| Компонент | Технология | Версия | Назначение |
|---|---|---|---|
| Веб-приложение | Python / Django | 3.13 / 6.1.3 | Маршруты, формы, интерфейс и миграции |
| База данных | PostgreSQL | 16 | Попытки, ответы и события |
| Интерфейс | Bootstrap | 5.3.3 | Адаптивное оформление |
| Контейнеры | Docker Compose | Текущий | Запуск приложения и базы |
| Резервная копия | pg_dump / psql | PostgreSQL 16 | Логический дамп и восстановление |

## Ограничения версии

- Нет входа, ролей и разграничения доступа.
- Подразделение вводится вручную и не проверяется по справочнику.
- События в журнале не помечаются прочитанными интерактивно.
- Фильтр журнала работает по статусу прохождения и не сохраняет настройки.
- Приложение использует сервер разработки Django, а не production-сервер.

## Документация

- [Руководство пользователя](Documentation/docs/user-guide.md)
- [Эксплуатация и восстановление](Documentation/docs/operations.md)
- [Разработка](Documentation/docs/development.md)
- [Сценарий проверки](Documentation/docs/testing.md)
- [Лицензия](LICENSE)
- [Как предложить изменение](Documentation/CONTRIBUTING.md)
- [Правила для ИИ-агентов](Documentation/AGENTS.md)
- [История версий](Documentation/CHANGELOG.md)
