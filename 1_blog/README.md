# Blog Application

Signup, login, logout; create, edit and delete your own posts; image upload, search, pagination and Django admin.

## Installation

Requires Python 3.10 or newer. In PowerShell, from this folder:

```
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations blog
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

On macOS/Linux, activate with `source venv/bin/activate`.

## Usage

The server runs at http://127.0.0.1:8000. Open `/` for the blog and `/admin/` for the admin panel.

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

Uploaded images in `media/` must be served by the web server when `DEBUG` is off.
