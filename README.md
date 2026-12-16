# Quiz

Викторина с панелью модератора, банком вопросов и двумя категориями игр.

## Запуск через Docker

В Windows откройте Docker Desktop и дождитесь запуска. В PowerShell перейдите в корень репозитория, где лежит `compose.yaml`, и выполните:

```powershell
docker compose up --build --wait
docker compose exec quiz python manage.py createsuperuser
```

Вторая команда нужна при первом запуске для создания учётной записи модератора. Откройте [страницу входа](http://127.0.0.1:8000/moderator/login/). Если порт `8000` занят, задайте `$env:QUIZ_PORT = "8001"` перед запуском и откройте страницу на порту `8001`.

При первом запуске создаётся новая база SQLite. Вопросы, учётные записи, загруженные файлы и ключ Django хранятся в томе Docker `quiz_data`. Команда `docker compose down` останавливает викторину, сохраняя том.

## Запуск в Windows

1. Установите Python 3.12 или новее с лаунчером `py`.
2. Откройте `Проект 3 курса/main/project` и запустите `start-quiz.cmd`.
3. Когда запустится сервер, откройте `http://127.0.0.1:8000/moderator/login/`.

Командный файл создаёт виртуальное окружение и `.env` при первом запуске, устанавливает зависимости и применяет миграции SQLite. Если в папке уже есть `db.sqlite3`, проект использует эту базу.

Чтобы создать учётную запись модератора, выполните в той же папке:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser --settings=project.local
```

## Ручной запуск

1. Перейдите в `Проект 3 курса/main/project`.
2. Создайте виртуальное окружение Python 3.12 или новее и установите зависимости командой `python -m pip install -r ../../requirements.txt`.
3. Скопируйте `.env.example` в `.env`. Задайте собственный `SECRET_KEY`.
4. Выполните `python manage.py migrate --settings=project.local`.
5. Запустите `python manage.py runserver --settings=project.local`.
6. Откройте `http://127.0.0.1:8000/moderator/login/`.

Для создания модератора выполните `python manage.py createsuperuser --settings=project.local`.
Локальный режим использует SQLite и внутренний слой WebSocket. Для рабочего сервера настройте базу данных и Redis через переменные окружения и используйте `project.settings`.

Изменения в учётных записях, ответах команд и банке вопросов хранятся в локальном файле `db.sqlite3`. Новые поля и категории добавляются миграциями.
