@echo off
setlocal
cd /d "%~dp0" || goto :failed
set "PYTHONDONTWRITEBYTECODE=1"
set "QUIZ_PYTHON=.venv\Scripts\python.exe"

if not exist "%QUIZ_PYTHON%" (
    py -3 -c "import sys; sys.exit(sys.version_info < (3, 12))" || goto :python_required
    py -3 -m venv .venv || goto :failed
)

"%QUIZ_PYTHON%" -c "import sys; sys.exit(sys.version_info < (3, 12))" || goto :python_required
"%QUIZ_PYTHON%" -m pip --disable-pip-version-check install -r "..\..\requirements.txt" || goto :failed

if not exist .env (
    "%QUIZ_PYTHON%" -c "import secrets; from pathlib import Path; Path('.env').open('x', encoding='utf-8').write('SECRET_KEY=' + secrets.token_hex(32) + '\n')" || goto :failed
)

"%QUIZ_PYTHON%" manage.py migrate --settings=project.local || goto :failed
echo Moderator login: http://127.0.0.1:8000/moderator/login/
"%QUIZ_PYTHON%" manage.py runserver 127.0.0.1:8000 --settings=project.local || goto :failed
exit /b 0

:python_required
echo Python 3.12 or newer with the py launcher is required. Use a virtual environment with that Python version.
pause
exit /b 1

:failed
echo Quiz could not start. See the error above.
pause
exit /b 1
