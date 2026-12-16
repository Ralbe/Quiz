# Quiz

Викторина с панелью модератора, банком вопросов и двумя категориями игр.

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
