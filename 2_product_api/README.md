# Product Catalogue API

CRUD REST API for products using ModelViewSet, a router and price validation.

## Installation

Requires Python 3.10 or newer. In PowerShell, from this folder:

```
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations products
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

On macOS/Linux, activate with `source venv/bin/activate`.

## Usage

The server runs at http://127.0.0.1:8000. Endpoints: `GET, POST /api/products/` and `GET, PUT, DELETE /api/products/<id>/`.

Run tests with `python manage.py test` or `pytest`.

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
