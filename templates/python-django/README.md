# {{projectName}}

A reusable Django starter template designed for modern Python backend and REST API development.

It provides a modular project structure, environment-based configuration, Django REST Framework integration, PostgreSQL support, API documentation, testing tools, and production server configurations.

## Features

- Django 5.2 LTS
- Django REST Framework
- Modular settings architecture
- SQLite for local development
- PostgreSQL for production
- Environment variable management with `python-dotenv`
- API filtering with `django-filter`
- OpenAPI schema and Swagger UI with `drf-spectacular`
- Static file serving with WhiteNoise
- Gunicorn (WSGI) and Uvicorn (ASGI)
- Pytest-based testing
- Test coverage with `pytest-cov`
- Code quality checks and formatting with Ruff
- Django admin
- Health-check endpoint

## Tech Stack

| Category | Technology |
|---|---|
| Backend | Django 5.2 |
| REST API | Django REST Framework |
| Filtering | django-filter |
| API Documentation | drf-spectacular |
| Development Database | SQLite |
| Production Database | PostgreSQL |
| Database Driver | psycopg |
| Environment Variables | python-dotenv |
| Static Files | WhiteNoise |
| WSGI Server | Gunicorn |
| ASGI Server | Uvicorn |
| Testing | pytest, pytest-django |
| Coverage | pytest-cov |
| Test Factories | factory-boy |
| Linting and Formatting | Ruff |

## Project Structure

```text
python-django/
│
├── apps/
│   ├── core/
│   │   ├── migrations/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── tests.py
│   │   └── views.py
│   └── __init__.py
│
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   ├── asgi.py
│   ├── urls.py
│   ├── wsgi.py
│   └── __init__.py
│
├── static/
│   └── css/
│
├── templates/
│
├── tests/
│   └── test_health.py
│
├── .env.example
├── .gitignore
├── manage.py
├── pyproject.toml
├── requirements.txt
└── requirements-dev.txt
```

## Prerequisites

- Python 3.11 or later
- pip
- Git

PostgreSQL is required when using the production settings.

## Getting Started

### 1. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 2. Install dependencies

For application dependencies:

```bash
pip install -r requirements.txt
```

For development dependencies, including testing and Ruff:

```bash
pip install -r requirements-dev.txt
```

### 3. Configure environment variables

Create your local environment file from the example.

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**Linux/macOS**

```bash
cp .env.example .env
```

Update `.env` with your actual configuration.

Generate a secure Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the generated value into `.env` as `SECRET_KEY`.

Never commit your actual `.env` file or expose production credentials.

### 4. Run database migrations

The default development configuration uses SQLite.

```bash
python manage.py migrate
```

### 5. Create a superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an administrator account.

### 6. Start the development server

```bash
python manage.py runserver
```

Open the health-check endpoint:

```text
http://127.0.0.1:8000/health/
```

## Available Endpoints

| Endpoint | Description |
|---|---|
| `/admin/` | Django administration |
| `/health/` | Application health check |
| `/api/schema/` | OpenAPI schema |
| `/api/docs/` | Swagger UI |

### Health Check

```http
GET /health/
```

Example response:

```json
{
    "status": "healthy",
    "message": "Django application is running"
}
```

### API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/api/docs/
```

OpenAPI schema:

```text
http://127.0.0.1:8000/api/schema/
```

## Settings Architecture

The project uses separate settings modules for different environments.

### Base Settings

`config/settings/base.py`

Contains shared configuration:

- Installed applications
- Middleware
- Database defaults
- Template configuration
- Static and media files
- Django REST Framework
- API documentation

### Development Settings

`config/settings/development.py`

Uses:

- `DEBUG = True`
- SQLite database
- Configurable allowed hosts

Run the application using development settings:

```bash
python manage.py runserver
```

### Production Settings

`config/settings/production.py`

Uses:

- `DEBUG = False`
- PostgreSQL database
- Required production secret key
- Required database name, username, and password
- Configurable allowed hosts
- CSRF trusted origins
- HTTPS and secure cookie settings
- HSTS security configuration

Production requires these environment variables:

| Variable | Required | Default |
|---|---|---|
| `SECRET_KEY` | Yes | None |
| `ALLOWED_HOSTS` | No | Empty |
| `CSRF_TRUSTED_ORIGINS` | No | Empty |
| `DB_NAME` | Yes | None |
| `DB_USER` | Yes | None |
| `DB_PASSWORD` | Yes | None |
| `DB_HOST` | No | `localhost` |
| `DB_PORT` | No | `5432` |

To use production settings with Django management commands:

```bash
python manage.py check --settings=config.settings.production
```

Ensure the PostgreSQL server and production environment variables are configured before running production migrations or starting the application.

**Deployment note:** Production security settings assume HTTPS is configured correctly. Review proxy, TLS termination, and HSTS settings before deployment.

## Testing

Run the test suite:

```bash
python -m pytest
```

Run tests with coverage:

```bash
python -m pytest --cov=apps --cov=config --cov-report=term-missing
```

## Code Quality

Check for linting issues:

```bash
ruff check .
```

Automatically fix supported linting issues:

```bash
ruff check . --fix
```

Format Python files:

```bash
ruff format .
```

Check formatting without modifying files:

```bash
ruff format --check .
```

## Production Servers

The project includes two production server options.

### Gunicorn (WSGI)

```bash
gunicorn config.wsgi:application
```

### Uvicorn (ASGI)

```bash
uvicorn config.asgi:application --host 0.0.0.0 --port 8000
```

Both entry points default to production settings. Configure the required environment variables before starting either server.

## Adding New Django Applications

## Adding New Django Applications

Create a new application inside the `apps/` directory:

```bash
python manage.py startapp accounts apps/accounts
```

Add its application configuration to `INSTALLED_APPS` in `config/settings/base.py`.

For example:

```python
"apps.accounts.apps.AccountsConfig",
```

Create models, serializers, views, URLs, and tests as required by your application.

## License

Refer to the repository's root LICENSE file for licensing information.