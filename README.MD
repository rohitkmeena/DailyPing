# DailyPing

A Django reminder dashboard with task tracking and Telegram notifications.

## Local setup

```bash
python -m venv venv
# Windows PowerShell
venv\Scripts\Activate.ps1
pip install -r requirements.txt
npm install
npm run build
python manage.py migrate
python manage.py runserver
```

Create a `.env` file from `.env.example` before running the project.

## Deployment

The project is prepared for a Python/Django host that supports a web process and an optional background worker.

Build command:

```bash
bash build.sh
```

Start command:

```bash
gunicorn config.wsgi:application
```

For automatic Telegram reminder checks, run a separate worker process:

```bash
python manage.py check_reminders
```

Set these environment variables on the hosting platform:

- `SECRET_KEY`
- `DEBUG=False`
- `ALLOWED_HOSTS`
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`
