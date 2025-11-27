# Django Docker Boilerplate

A production-ready boilerplate for Django applications using PostgreSQL, Docker, and Docker Compose. This setup includes development tools, linting, testing, and pre-commit hooks.

## Features

- 🐳 **Docker & Docker Compose** - Containerized development environment
- 🐘 **PostgreSQL** - Production-ready database
- 🧪 **Testing** - Django test framework configured
- 🎨 **Code Formatting** - Black, isort, and Flake8
- 🪝 **Pre-commit Hooks** - Automated code quality checks
- 📝 **Makefile** - Common commands simplified
- 🔄 **Rename Script** - Easy project renaming
- 🚀 **CI/CD Pipelines** - GitHub Actions for automated testing and Docker builds

## Quick Start

### Prerequisites

- Docker
- Docker Compose
- Python 3.11+ (for local development)

### Installation

1. **Clone or download this boilerplate**

2. **Copy the environment file**
   ```bash
   cp .env.example .env
   ```

3. **Build and start the containers**
   ```bash
   make build
   make up
   ```

4. **Access the application**
   - Open your browser to `http://localhost:8000`
   - Admin interface: `http://localhost:8000/admin`

## Project Structure

```
.
├── core/                   # Django project configuration
│   ├── __init__.py
│   ├── settings.py        # Django settings (env-based)
│   ├── urls.py            # URL configuration
│   ├── wsgi.py            # WSGI application
│   └── tests.py           # Basic tests
├── .env                   # Environment variables (not in git)
├── .env.example           # Example environment variables
├── .gitignore             # Git ignore rules
├── .pre-commit-config.yaml # Pre-commit hooks configuration
├── docker-compose.yml     # Docker Compose configuration
├── Dockerfile             # Docker image definition
├── entrypoint.sh          # Container entrypoint script
├── Makefile               # Common commands
├── manage.py              # Django management script
├── rename_project.py      # Project rename utility
├── requirements.txt       # Python dependencies
├── requirements-dev.txt   # Development dependencies
├── setup.cfg              # Flake8 configuration
└── .github/
    └── workflows/         # GitHub Actions workflows
        ├── ci.yml         # CI pipeline (tests, linting)
        └── docker.yml     # Docker build and push
```

## Available Commands

### Using Make

```bash
make build    # Build Docker images
make up       # Start containers
make down     # Stop containers
make test     # Run tests
make lint     # Run linting checks
make format   # Auto-format code
make clean    # Clean Python cache files
```

### Using Docker Compose Directly

```bash
docker-compose build                    # Build images
docker-compose up                       # Start services
docker-compose down                     # Stop services
docker-compose run --rm web <command>   # Run a command in the web container
```

### Django Management Commands

```bash
# Create migrations
docker-compose run --rm web python manage.py makemigrations

# Apply migrations
docker-compose run --rm web python manage.py migrate

# Create superuser
docker-compose run --rm web python manage.py createsuperuser

# Collect static files
docker-compose run --rm web python manage.py collectstatic

# Django shell
docker-compose run --rm web python manage.py shell
```

## Renaming the Project

To rename the project from the default `core` to your own project name:

```bash
python3 rename_project.py myproject
docker-compose up --build
```

This will:
- Rename the `core` directory
- Update all references in `manage.py`, `settings.py`, and `wsgi.py`
- Prompt you to rebuild the containers

## Development Workflow

### 1. Setting Up Pre-commit Hooks

```bash
# Install pre-commit hooks locally (optional, for local development)
pip install pre-commit
pre-commit install
```

### 2. Running Tests

```bash
# Run all tests
make test

# Run specific test
docker-compose run --rm web python manage.py test core.tests.SmokeTest
```

### 3. Code Quality

```bash
# Check code style
make lint

# Auto-format code
make format
```

### 4. Database Management

```bash
# Access PostgreSQL shell
docker-compose exec db psql -U postgres

# Create a database backup
docker-compose exec db pg_dump -U postgres postgres > backup.sql

# Restore a database backup
docker-compose exec -T db psql -U postgres postgres < backup.sql
```

## Environment Variables

Configure your application using the `.env` file:

| Variable | Description | Default |
|----------|-------------|---------|
| `DEBUG` | Enable debug mode | `1` |
| `SECRET_KEY` | Django secret key | `change_me_in_production` |
| `DJANGO_ALLOWED_HOSTS` | Allowed hosts | `localhost 127.0.0.1 [::1]` |
| `SQL_ENGINE` | Database engine | `django.db.backends.postgresql` |
| `SQL_DATABASE` | Database name | `postgres` |
| `SQL_USER` | Database user | `postgres` |
| `SQL_PASSWORD` | Database password | `postgres` |
| `SQL_HOST` | Database host | `db` |
| `SQL_PORT` | Database port | `5432` |

## Production Deployment

### Security Checklist

Before deploying to production:

1. **Change the SECRET_KEY**
   ```bash
   python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
   ```

2. **Set DEBUG to 0**
   ```
   DEBUG=0
   ```

3. **Update ALLOWED_HOSTS**
   ```
   DJANGO_ALLOWED_HOSTS=yourdomain.com www.yourdomain.com
   ```

4. **Use strong database credentials**

5. **Configure static files**
   - Set up a static file server (nginx, whitenoise, etc.)
   - Run `collectstatic`

6. **Use a production WSGI server**
   - Gunicorn is already included in `requirements.txt`
   - Update docker-compose command:
     ```yaml
     command: gunicorn core.wsgi:application --bind 0.0.0.0:8000
     ```

7. **Set up HTTPS**
   - Use a reverse proxy (nginx, Caddy, etc.)
   - Configure SSL certificates

## CI/CD Pipelines

This boilerplate includes GitHub Actions workflows for continuous integration and deployment.

### CI Workflow (`.github/workflows/ci.yml`)

Automatically runs on every push and pull request:

- **Linting**: Checks code style with Black, Flake8, and isort
- **Testing**: Runs Django tests with PostgreSQL
- **Migration Check**: Ensures no missing migrations

### Docker Workflow (`.github/workflows/docker.yml`)

Automatically builds and pushes Docker images:

- **Triggers**: Runs on pushes to `main` branch and version tags
- **Registry**: Pushes to GitHub Container Registry (ghcr.io)
- **Security**: Scans images with Trivy for vulnerabilities
- **Caching**: Uses GitHub Actions cache for faster builds

### Setting Up CI/CD

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/yourrepo.git
   git push -u origin main
   ```

2. **Enable GitHub Actions**
   - GitHub Actions are enabled by default for public repositories
   - For private repositories, go to Settings → Actions → General

3. **Container Registry Permissions**
   - The workflows use `GITHUB_TOKEN` which is automatically provided
   - No additional secrets needed for GitHub Container Registry

4. **View Workflow Runs**
   - Go to the "Actions" tab in your GitHub repository
   - Click on a workflow run to see detailed logs

### Badge Status

Add these badges to your README to show CI/CD status:

```markdown
![CI](https://github.com/yourusername/yourrepo/workflows/CI/badge.svg)
![Docker Build](https://github.com/yourusername/yourrepo/workflows/Docker%20Build/badge.svg)
```

### Using the Docker Image

Once the Docker workflow runs, you can pull and use the image:

```bash
# Pull the latest image
docker pull ghcr.io/yourusername/yourrepo:main

# Run the image
docker run -p 8000:8000 ghcr.io/yourusername/yourrepo:main
```

## Troubleshooting

### Port Already in Use

If port 8000 is already in use:
```bash
# Change the port in docker-compose.yml
ports:
  - "8001:8000"  # Use 8001 instead
```

### Database Connection Issues

```bash
# Check if the database is running
docker-compose ps

# View database logs
docker-compose logs db

# Restart the database
docker-compose restart db
```

### Permission Denied on entrypoint.sh

```bash
chmod +x entrypoint.sh
```

### Rebuilding from Scratch

```bash
# Stop and remove all containers, networks, and volumes
docker-compose down -v

# Rebuild
make build
make up
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting: `make test && make lint`
5. Commit your changes (pre-commit hooks will run)
6. Push to your fork
7. Create a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Docker Documentation](https://docs.docker.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Black Code Formatter](https://black.readthedocs.io/)
- [Flake8 Linter](https://flake8.pycqa.org/)
