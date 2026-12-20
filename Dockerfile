
FROM python:3.13-slim

WORKDIR /app

# Вывод логов без буферизации
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Установка зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN addgroup --system --gid 10001 cyberquiz \
    && adduser --system --uid 10001 --ingroup cyberquiz --home /app cyberquiz

# Копирование только файлов приложения
COPY --chown=cyberquiz:cyberquiz manage.py .
COPY --chown=cyberquiz:cyberquiz config/ ./config/
COPY --chown=cyberquiz:cyberquiz core/ ./core/
COPY --chown=cyberquiz:cyberquiz templates/ ./templates/
COPY --chown=cyberquiz:cyberquiz static/ ./static/

RUN mkdir -p staticfiles && chown cyberquiz:cyberquiz staticfiles
USER cyberquiz

RUN DJANGO_DEBUG=true python manage.py collectstatic --noinput

# Порт приложения
EXPOSE 8080

# Применение миграций и запуск Django
CMD ["sh", "-c", "python manage.py migrate --noinput && exec python manage.py runserver 0.0.0.0:8080"]
