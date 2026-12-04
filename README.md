# Emel C. Rosas Django Portfolio

A responsive Django 5.0.4 portfolio with a SQLite-backed contact form.

## Local setup

Use Python 3.10 or newer.

```bash
cd django_portfolio
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Contact submissions appear in Django admin.

## PythonAnywhere deployment

1. Upload the project directory and create a virtualenv.
2. Install `requirements.txt`.
3. Set these environment variables in the WSGI configuration:
   - `DJANGO_SECRET_KEY`
   - `DJANGO_DEBUG=0`
   - `DJANGO_ALLOWED_HOSTS=your-username.pythonanywhere.com`
   - `DJANGO_CSRF_TRUSTED_ORIGINS=https://your-username.pythonanywhere.com`
4. Configure the WSGI file to use `django_project.wsgi`.
5. Run `python manage.py migrate` and `python manage.py collectstatic --noinput`.
