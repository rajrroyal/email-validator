# Email Validation SaaS

Comprehensive credit-based email validation platform built with Django, FastAPI, and React.

## Architecture

- **Django** (`config/`, `apps/`): admin panel, billing, wallets, API orchestration.
- **FastAPI** (`fastapi_service/`): performs deep validation (syntax, DNS, SMTP).
- **React** (`frontend/`): modern single-page application for email validation.
- **Celery + Redis**: async tasks for heavy work and maintenance.
- **PostgreSQL**: primary database.
- **Docker Compose**: orchestrates all services.

## Key Paths

- Django models: `apps/users/models.py`, `apps/billing/models.py`, `apps/validation/models.py`.
- FastAPI engine: `fastapi_service/`.
- React frontend: `frontend/src/`.
- Tests: `tests/django/`, `tests/fastapi/`.

## Quickstart with Docker

### Prerequisites

- Docker and Docker Compose installed
- Node.js 20+ (for local frontend development, optional)

### Step-by-Step Setup (Current Server Setup)

1. **Clone and configure environment:**
   ```bash
   cp env.example .env
   # Edit .env and update secrets if needed (defaults work for development)
   ```

2. **Build all Docker images:**
   ```bash
   docker compose build
   ```

3. **Run database migrations:**
   ```bash
   docker compose run --rm web python manage.py migrate
   ```

4. **Create a superuser (optional, for Django admin):**
   ```bash
   docker compose run --rm web python manage.py createsuperuser
   ```

5. **Start all services:**
   ```bash
   docker compose up -d
   ```

   This starts:
   - **PostgreSQL** (internal Docker network)
   - **Redis** (internal Docker network)
   - **Django** (web service)
   - **FastAPI** (validator service)
   - **Celery Worker** (background tasks)
   - **Celery Beat** (scheduled tasks)
   - **React Frontend** (internal)
   - **Nginx** (internal gateway on `127.0.0.1:18080`)

6. **Access the application:**
   - **Production domain**: https://mailmerit.com
   - **Django Admin**: https://mailmerit.com/admin/
   - **FastAPI via gateway**: https://mailmerit.com/validate, https://mailmerit.com/auth

### Development Mode (Frontend Only)

If you want to develop the frontend locally with hot-reload:

1. **Install frontend dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Start frontend dev server:**
   ```bash
   npm run dev
   ```

   The frontend will run on http://localhost:3000 with Vite's proxy configured to forward API calls to FastAPI at http://localhost:8001.

3. **Keep Docker services running** (for backend):
   ```bash
   docker compose up -d postgres redis validator celery_worker celery_beat
   ```

### Deploy After Code Changes

Follow this every time you update code on server.

Run the one-command deploy script:
```bash
./scripts/deploy.sh
```

Manual steps (same flow as script):

1. **Pull latest code**
   ```bash
   cd /var/www/html/projects/mailmerit
   git pull
   ```

2. **Update environment if needed**
   ```bash
   nano .env
   ```

3. **Rebuild and restart changed services**
   ```bash
   docker compose up -d --build web validator frontend celery_worker celery_beat nginx
   ```

4. **Apply database migrations (required when Django models change)**
   ```bash
   docker compose exec -T web python manage.py migrate
   ```

5. **Collect static files (if Django static assets changed)**
   ```bash
   docker compose exec -T web python manage.py collectstatic --noinput
   ```

6. **Sanity checks**
   ```bash
   docker compose ps
   docker compose logs --tail=100 web
   docker compose logs --tail=100 validator
   curl -I https://mailmerit.com
   curl -X POST https://mailmerit.com/validate -H "Content-Type: application/json" -d '{"email":"test@gmail.com"}'
   ```

7. **Apache reload (only if Apache vhost files changed)**
   ```bash
   sudo apache2ctl configtest && sudo systemctl reload apache2
   ```

### Useful Docker Commands

```bash
# View logs
docker compose logs -f

# View logs for specific service
docker compose logs -f frontend
docker compose logs -f validator
docker compose logs -f web
docker compose logs -f nginx

# Stop all services
docker compose down

# Stop and remove volumes (clears database)
docker compose down -v

# Rebuild specific services
docker compose build frontend
docker compose build web validator

# Run Django management commands
docker compose run --rm web python manage.py migrate
docker compose run --rm web python manage.py createsuperuser
docker compose run --rm web python manage.py shell

# Run tests
docker compose run --rm web pytest tests/django
docker compose run --rm validator pytest tests/fastapi
```

### Testing the API

**Public validation endpoint (no auth required):**
```bash
curl -X POST https://mailmerit.com/validate \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com"}'
```

**Signup:**
```bash
curl -X POST https://mailmerit.com/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"secret123","name":"John Doe"}'
```

**Login:**
```bash
curl -X POST https://mailmerit.com/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"secret123"}'
```

## Project Structure

```
project/
├── apps/              # Django apps (users, billing, validation, api)
├── config/            # Django settings
├── fastapi_service/   # FastAPI validation engine
├── frontend/          # React frontend application
├── docker/            # Dockerfiles for each service
├── nginx/             # Nginx configuration
├── requirements/      # Python dependencies
└── docker-compose.yml # Docker orchestration
```

## Domain / SSL (Current Production)

Current production architecture:
- Apache is public on `80/443`
- Apache reverse-proxies to Docker nginx on `127.0.0.1:18080`
- Docker nginx routes internally to `frontend`, `web`, and `validator`

### Apache vhost
- Site file: `/etc/apache2/sites-available/mailmerit.com.conf`
- SSL site file (created by certbot): `/etc/apache2/sites-available/mailmerit.com-le-ssl.conf`

### SSL renew
```bash
sudo certbot renew --dry-run
systemctl list-timers --all | grep certbot
```

### If Apache config changes
```bash
sudo apache2ctl configtest
sudo systemctl reload apache2
```

## Environment Variables

Key variables in `.env`:

- `DAILY_VALIDATION_LIMIT`: Daily free validations per user/IP (default: 10)
- `API_SHARED_SECRET`: Secret for FastAPI internal endpoints
- `POSTGRES_HOST`: Database host (use `postgres` in Docker)
- `REDIS_URL`: Redis connection URL
- `DJANGO_SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (1 for development)


