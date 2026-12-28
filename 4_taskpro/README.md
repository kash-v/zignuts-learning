# 4_taskpro

    pip install -r requirements.txt
    python manage.py makemigrations tasks
    python manage.py migrate
    python manage.py runserver

Before migrating, run `CREATE DATABASE taskpro;` in MySQL and set DB_USER and DB_PASSWORD as environment variables.
