# Cubyc Fest Events Site (`fest_site`)

A lightweight, database-free Django web application that renders Cubyc Fest events dynamically from an in-memory Python list of dictionaries in `events/views.py`.

## Features

- **Database-free setup**: `DATABASES = {}` in `fest_site/settings.py`, with `admin`, `auth`, `contenttypes`, `sessions`, and `messages` removed—no `db.sqlite3` file is created and `runserver` reports zero unapplied-migration warnings.
- **Template inheritance**: `templates/base.html` holds the single shared header, navigation, footer, and external stylesheet (`static/css/style.css`).
- **Dynamic event cards & search**: Supports `?q=` case-insensitive title search, `{% empty %}` fallback, seat availability badges (`Sold out`, `Hurry, only few seats left!`, `N seats available`), and free/paid fee formatting.
- **Friendly 404 handling**: Unknown event IDs (such as `/event/999/`) return HTTP 404 with a friendly `event_not_found.html` page, and `handler404` renders `404.html` when `DEBUG=False`.

## Local Setup & Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. (Optional) Collect static files:
   ```bash
   python manage.py collectstatic --no-input
   ```
3. Run the development server:
   ```bash
   python manage.py runserver
   ```
4. Open http://127.0.0.1:8000/ in your browser.

## Verification Commands

```bash
python manage.py check
python manage.py test
```

## Deploy on Render

This repository includes `requirements.txt`, `Procfile`, and `render.yaml` configured for a database-free Render deployment:

1. Push the project to a GitHub/GitLab repository.
2. In the Render dashboard, choose **New + -> Blueprint** and select the repository (Render reads `render.yaml` automatically).
   - Or create a **Web Service** manually with:
     - **Build Command**: `pip install -r requirements.txt && python manage.py collectstatic --no-input`
     - **Start Command**: `gunicorn fest_site.wsgi`
     - **Environment Variables**:
       - `SECRET_KEY` (generated secret value)
       - `DEBUG=False`
       - `ALLOWED_HOSTS=.onrender.com,localhost,127.0.0.1`
3. Deploy and visit your `.onrender.com` URL. No database service is required.
