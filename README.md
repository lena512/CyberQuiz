# CyberQuiz

CyberQuiz — корпоративная обучающая платформа для изучения основ информационной безопасности и проверки знаний сотрудников.

## Функции

- Изучение пяти тем курса с примерами.
- Дополнительный курс по финансовым процессам компании: платежи, реквизиты поставщиков, сверка счетов и непрерывность расчётов.
- Прохождение теста из пяти вопросов с указанием подразделения сотрудника.
- Отдельное сохранение попыток двух курсов, с просмотром карточки результата, разбором ответов и фильтрацией журнала по статусу.
- Просмотр и сохранение событий о завершённых тестированиях.

## Правила

- Тест отправляется только после ответа на все пять вопросов.
- Подразделение обязательно и ограничено 100 символами.
- Для зачёта нужно минимум три правильных ответа.
- Попытка связывается с выбранным курсом; разбор результата использует вопросы именно этого курса.
- Каждая попытка сохраняется отдельно вместе с ответами и событием.
- Новые пользователи, роли и внешняя регистрация в этой версии не предусмотрены.

## Быстрая установка

Репозиторий: https://github.com/lena512/CyberQuiz

Ветка: `main`

Образ: `lena512/mispisit-lab1:0.0.9` (версия приложения 0.0.9)

Адрес: http://localhost:8080

Для запуска скачайте Compose-файл, сгенерируйте локальные секреты и выполните `docker compose pull` и `docker compose up -d`. Образ содержит оба курса и PostgreSQL 19. Файл `.env` остаётся только на вашем компьютере и не добавляется в Git.

Linux / macOS (создать отдельные случайные учётные данные для БД и Django):

```bash
mkdir -p CyberQuiz && cd CyberQuiz
curl -fL -o docker-compose.yml https://raw.githubusercontent.com/lena512/CyberQuiz/main/docker-compose.yml
umask 077
DB_ADMIN_USER="quiz_admin_$(openssl rand -hex 12)"
DB_USER="quiz_$(openssl rand -hex 12)"
test ! -e .env || { echo ".env already exists; refusing to overwrite it" >&2; exit 1; }
{
  printf 'DB_NAME=cyberquiz\nDB_ADMIN_USER=%s\nDB_ADMIN_PASSWORD=%s\n' \
    "$DB_ADMIN_USER" "$(openssl rand -base64 48 | tr -d '\n')"
  printf 'DB_USER=%s\nDB_PASSWORD=%s\nDJANGO_SECRET_KEY=%s\n' \
    "$DB_USER" "$(openssl rand -base64 48 | tr -d '\n')" \
    "$(openssl rand -base64 64 | tr -d '\n')"
} > .env
docker compose pull
docker compose up -d
```

Windows PowerShell (создать отдельные случайные учётные данные для БД и Django):

```powershell
New-Item -ItemType Directory -Force CyberQuiz
Set-Location CyberQuiz
Invoke-WebRequest -UseBasicParsing -Uri https://raw.githubusercontent.com/lena512/CyberQuiz/main/docker-compose.yml -OutFile docker-compose.yml
if (Test-Path .env) { throw "Файл .env уже существует; не перезаписывайте его автоматически." }
$rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()
function New-RandomHex {
    param([int]$Length)
    $bytes = New-Object byte[] $Length
    $rng.GetBytes($bytes)
    [BitConverter]::ToString($bytes).Replace("-", "").ToLowerInvariant()
}
function New-RandomSecret {
    param([int]$Length)
    $bytes = New-Object byte[] $Length
    $rng.GetBytes($bytes)
    [Convert]::ToBase64String($bytes).TrimEnd("=")
}
$content = @"
DB_NAME=cyberquiz
DB_ADMIN_USER=quiz_admin_$(New-RandomHex 12)
DB_ADMIN_PASSWORD=$(New-RandomSecret 48)
DB_USER=quiz_$(New-RandomHex 12)
DB_PASSWORD=$(New-RandomSecret 48)
DJANGO_SECRET_KEY=$(New-RandomSecret 64)
"@
[IO.File]::WriteAllText((Join-Path (Get-Location) ".env"), $content, [Text.UTF8Encoding]::new($false))
$rng.Dispose()
docker compose pull
docker compose up -d
```

На главной странице должна отобразиться версия приложения `0.0.9`.
Материалы лабораторных работ, отчёты и скриншоты находятся в `docs/`, `reports/` и `screenshots/`, и исключены из Docker build context.

Если у вас уже запущена версия с PostgreSQL 16, сначала сохраните переносимый дамп и перенесите данные по шагам из [инструкции обновления PostgreSQL](docs/operations.md). Не подключайте старый том напрямую к PostgreSQL 19 и не выполняйте `docker compose down -v`.

## Стек и компоненты

| Компонент | Технология | Версия | Назначение |
|---|---|---|---|
| Веб-приложение | Python / Django | 3.13 / 6.1.3 | Маршруты, формы, интерфейс и миграции |
| База данных | PostgreSQL | 19 | Попытки, ответы и события |
| Интерфейс | Bootstrap | 5.3.3 | Адаптивное оформление |
| Контейнеры | Docker Compose | Текущий | Запуск приложения и базы |
| Резервная копия | pg_dump / psql | PostgreSQL 19 | Логический дамп и восстановление |

## Ограничения версии

- Нет входа, ролей и разграничения доступа.
- Compose публикует приложение только на `127.0.0.1`; встроенный Django development server предназначен только для локального учебного запуска, не для Интернета.
- Подразделение вводится вручную и не проверяется по справочнику.
- События в журнале не помечаются прочитанными интерактивно.
- Фильтр журнала работает по статусу прохождения и не сохраняет настройки.
- Приложение использует сервер разработки Django, а не production-сервер.

## Документация

- [Руководство пользователя](docs/user-guide.md)
- [Эксплуатация и восстановление](docs/operations.md)
- [Разработка](docs/development.md)
- [Сценарий проверки](docs/testing.md)
- [Лицензия](LICENSE)
- [Как предложить изменение](CONTRIBUTING.md)
- [Правила для ИИ-агентов](AGENTS.md)
- [История версий](CHANGELOG.md)
