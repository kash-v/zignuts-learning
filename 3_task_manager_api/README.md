# Task Manager API

## Overview

A REST API for managing personal tasks, built with Django, Django REST Framework and JWT authentication.

## Features

- User registration and login with JWT
- List, create, update and delete tasks
- Task fields: title, description, due date, priority and status
- Each user can access only their own tasks

## Setup

Requires Python 3.10 or newer.

1. Open the `3_task_manager_api` folder.
2. Create and activate a virtual environment:

        python -m venv venv
        venv\Scripts\Activate.ps1

   On macOS/Linux, use `source venv/bin/activate`.
3. Install the requirements:

        python -m pip install -r requirements.txt

4. Create the tables and start the server:

        python manage.py makemigrations tasks
        python manage.py migrate
        python manage.py runserver

## API

| Method | URL | Purpose |
|---|---|---|
| POST | `/api/register/` | Create an account (`username`, `password` of 8+ characters) |
| POST | `/api/login/` | Get an access token |
| GET, POST | `/tasks/` | List or create tasks |
| PUT, DELETE | `/tasks/<id>/` | Update or delete a task |

Task requests need the header `Authorization: Bearer <access token>`.

Example task:

        {"title": "Study Django", "due_date": "2027-01-05", "priority": "high"}

## Deployment

Set these on the server, in the same session that starts the app:

```
$env:SECRET_KEY="a-long-random-value"
$env:DEBUG="0"
$env:ALLOWED_HOSTS="your-domain.com"
```

Then run:

```
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
waitress-serve --port=8000 config.wsgi:application
```

Put the app behind a reverse proxy with HTTPS.
