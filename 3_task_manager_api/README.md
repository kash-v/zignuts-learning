# 3_task_manager_api

    pip install -r requirements.txt
    python manage.py makemigrations tasks
    python manage.py migrate
    python manage.py runserver

POST /api/register/ and /api/login/, then send `Authorization: Bearer <access>` to /tasks/.
