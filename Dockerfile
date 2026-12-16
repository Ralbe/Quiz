FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=project.docker

WORKDIR /app

COPY ["Проект 3 курса/requirements.txt", "./requirements.txt"]
RUN python -m pip install --no-cache-dir -r requirements.txt \
    && useradd --uid 10001 --no-create-home quiz \
    && install -d -o quiz -g quiz /data /data/media

COPY --chown=quiz:quiz ["Проект 3 курса/main/project/", "./"]
COPY --chmod=755 docker-entrypoint.sh /usr/local/bin/quiz-entrypoint
RUN SECRET_KEY=collectstatic python manage.py collectstatic --noinput

USER quiz
EXPOSE 8000
ENTRYPOINT ["/usr/local/bin/quiz-entrypoint"]
CMD ["daphne", "-b", "0.0.0.0", "-p", "8000", "project.asgi:application"]
