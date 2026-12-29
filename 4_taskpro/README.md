# TaskPro: Personal Task Management App

## Overview

TaskPro is a full-stack web app for managing personal tasks. Each user creates an account, logs in and works with a private task list: what needs doing, when it is due, how important it is and whether it is finished.

| Layer | Technology |
|---|---|
| Backend | Django and Django REST Framework |
| Authentication | JWT (`djangorestframework-simplejwt`) |
| Database | MySQL, accessed through the Django ORM |
| Frontend | HTML, CSS, Bootstrap and JavaScript (Fetch API) |

### How it works

1. The browser loads a single page from Django.
2. On login, the API returns an access token, which the page keeps in `sessionStorage`.
3. Each task request sends that token, so the API knows which user is asking.
4. The API reads or changes only that user's tasks and returns JSON, and the page updates without reloading.

### Project structure

| Path | Contents |
|---|---|
| `config/` | Settings, URL routes and WSGI entry point |
| `tasks/models.py` | The `Task` model |
| `tasks/serializers.py` | Validation and JSON conversion for users and tasks |
| `tasks/views.py` | Registration, task operations, filtering and sorting |
| `templates/index.html` | The whole frontend |

## Features

### Accounts and security
- Register with a unique username and a password of at least 8 characters.
- Log in with JWT authentication, and log out from the dashboard.
- Each user can see and change only their own tasks.
- When the access token expires (5 minutes by default), you are asked to log in again.

### Task management
- Create a task with a title, description, due date, priority (low, medium, high) and status (pending, completed). Title and due date are required.
- Edit any task, or delete it.
- Mark a pending task as completed with one click.

### Finding tasks
- Filter by status (all, completed, pending) and by priority.
- Search by title, ignoring letter case.
- Tasks are sorted by due date, earliest first.

### Interface
- Priority colours and struck-through completed tasks.
- Success and validation messages shown on the page.

## Setup guide

### Before you start

Install Python 3.10 or newer, Git and MySQL Server 8.0.11 or newer. Check the first two:

        python --version
        git --version

### 1. Get the code

        git clone https://github.com/kash-v/zignuts-learning.git
        cd zignuts-learning

Then open the `4_taskpro` folder. If it is inside another folder, include that in the path.

### 2. Create a virtual environment

        python -m venv venv
        venv\Scripts\Activate.ps1

On macOS/Linux, run `source venv/bin/activate`. Your prompt should now start with `(venv)`.

### 3. Install the requirements

        python -m pip install -r requirements.txt

### 4. Create the database

Open the MySQL command line client and run:

        CREATE DATABASE taskpro;

### 5. Set your database login

        $env:DB_USER="root"
        $env:DB_PASSWORD="your_password"

`DB_NAME`, `DB_HOST` and `DB_PORT` default to `taskpro`, `127.0.0.1` and `3306`. These values last only for the current terminal.

### 6. Create the tables

        python manage.py makemigrations tasks
        python manage.py migrate

### 7. Start the server

        python manage.py runserver

### 8. Try the app

Open http://127.0.0.1:8000, choose a username and password, click **Register**, then **Log in**. Add a task, edit it, mark it completed, try the filters and delete it.

### Troubleshooting

| Problem | Fix |
|---|---|
| `No module named 'django'` | Activate `venv`, then repeat step 3 |
| `Access denied for user` | Set the correct `DB_PASSWORD` in this terminal |
| `Unknown database 'taskpro'` | Complete step 4 |
| `Can't connect to MySQL server` | Start the MySQL service |
| Scripts are disabled in PowerShell | Run `Set-ExecutionPolicy -Scope Process RemoteSigned` |

## Run commands

After the first setup, start the app from the `4_taskpro` folder with MySQL running:

        venv\Scripts\Activate.ps1
        $env:DB_USER="root"
        $env:DB_PASSWORD="your_password"
        python manage.py migrate
        python manage.py runserver

Press Ctrl+C to stop the server.

## API

| Method | URL | Purpose |
|---|---|---|
| POST | `/api/register/` | Create an account |
| POST | `/api/login/` | Get a JWT |
| GET, POST | `/tasks/` | List or create tasks |
| GET, PUT, PATCH, DELETE | `/tasks/<id>/` | View, update or delete a task |

`GET /tasks/` accepts `status`, `priority` and `search` query parameters. Task requests need the header `Authorization: Bearer <access token>`.

## Screenshots

### Login and register
![Login and register](screenshots/1-login.png)

### Dashboard
![Dashboard](screenshots/2-dashboard.png)

### Editing a task
![Editing a task](screenshots/3-edit.png)

### Deleting a task
![Deleting a task](screenshots/5-delete.png)

### Filtered and completed tasks
![Filtered tasks](screenshots/4-filter.png)

## Demo recording

[Watch the full flow](screenshots/demo.mp4)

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
