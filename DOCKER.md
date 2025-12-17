# Docker Setup Guide

Complete guide to running the Email Validation SaaS project with Docker.

## Quick Start

```bash
# 1. Copy environment file
cp env.example .env

# 2. Build all services
docker compose build

# 3. Run migrations
docker compose run --rm web python manage.py migrate

# 4. Create superuser (optional)
docker compose run --rm web python manage.py createsuperuser

# 5. Start all services
docker compose up -d

# 6. Access the application
# Frontend: http://localhost:3000 or http://localhost
# Django Admin: http://localhost/admin/
# FastAPI Docs: http://localhost:8001/docs
```

## Services

The Docker Compose setup includes:

| Service | Port | Description |
|---------|------|-------------|
| `postgres` | 5432 | PostgreSQL database |
| `redis` | 6379 | Redis cache and Celery broker |
| `web` | - | Django application (Gunicorn) |
| `validator` | 8001 | FastAPI validation engine |
| `celery_worker` | - | Celery worker for async tasks |
| `celery_beat` | - | Celery beat scheduler |
| `frontend` | 3000 | React frontend (Nginx) |
| `nginx` | 80 | Main reverse proxy |

## Architecture

```
┌─────────────┐
│   Browser   │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│    Nginx    │ (Port 80)
│  (Reverse   │
│    Proxy)   │
└──────┬──────┘
       │
       ├───► / ──────────► Frontend (React)
       ├───► /admin ──────► Django (Web)
       ├───► /validate ───► FastAPI (Validator)
       └───► /auth ───────► FastAPI (Validator)
```

## Development Workflow

### Full Docker Setup (Recommended)

All services run in Docker:

```bash
# Start everything
docker compose up -d

# View logs
docker compose logs -f

# Stop everything
docker compose down
```

### Hybrid Setup (Frontend Local, Backend Docker)

For faster frontend development with hot-reload:

```bash
# 1. Start backend services
docker compose up -d postgres redis validator celery_worker celery_beat

# 2. In another terminal, start frontend dev server
cd frontend
npm install
npm run dev
```

The frontend dev server (Vite) will proxy API calls to `http://localhost:8001`.

## Common Commands

### View Logs

```bash
# All services
docker compose logs -f

# Specific service
docker compose logs -f frontend
docker compose logs -f validator
docker compose logs -f web
docker compose logs -f celery_worker
```

### Database Operations

```bash
# Run migrations
docker compose run --rm web python manage.py migrate

# Create superuser
docker compose run --rm web python manage.py createsuperuser

# Django shell
docker compose run --rm web python manage.py shell

# Access PostgreSQL directly
docker compose exec postgres psql -U postgres -d email_validator
```

### Rebuild Services

```bash
# Rebuild all
docker compose build

# Rebuild specific service
docker compose build frontend
docker compose build validator
docker compose build web
```

### Clean Up

```bash
# Stop and remove containers
docker compose down

# Stop, remove containers, and volumes (⚠️ deletes database)
docker compose down -v

# Remove unused images
docker image prune
```

## Troubleshooting

### Frontend not loading

1. Check if frontend container is running:
   ```bash
   docker compose ps frontend
   ```

2. Check frontend logs:
   ```bash
   docker compose logs frontend
   ```

3. Rebuild frontend:
   ```bash
   docker compose build frontend
   docker compose up -d frontend
   ```

### API calls failing

1. Verify FastAPI is running:
   ```bash
   curl http://localhost:8001/health
   ```

2. Check validator logs:
   ```bash
   docker compose logs validator
   ```

3. Verify CORS settings in `fastapi_service/main.py`

### Database connection errors

1. Ensure PostgreSQL is running:
   ```bash
   docker compose ps postgres
   ```

2. Check database logs:
   ```bash
   docker compose logs postgres
   ```

3. Verify `.env` has correct database settings:
   ```
   POSTGRES_HOST=postgres
   POSTGRES_DB=email_validator
   POSTGRES_USER=postgres
   POSTGRES_PASSWORD=postgres
   ```

### Port conflicts

If ports are already in use, modify `docker-compose.yml`:

```yaml
services:
  frontend:
    ports:
      - "3001:80"  # Change from 3000:80
  validator:
    ports:
      - "8002:8000"  # Change from 8001:8000
```

## Environment Variables

Key variables in `.env`:

- `DAILY_VALIDATION_LIMIT`: Free validations per day (default: 10)
- `API_SHARED_SECRET`: Secret for FastAPI internal endpoints
- `POSTGRES_HOST`: Use `postgres` in Docker (not `localhost`)
- `REDIS_URL`: Use `redis://redis:6379/0` in Docker
- `FASTAPI_URL`: Use `http://validator:8000` for internal calls

## Production Considerations

For production deployment:

1. Set `DEBUG=0` in `.env`
2. Use strong secrets for `DJANGO_SECRET_KEY` and `API_SHARED_SECRET`
3. Configure proper `ALLOWED_HOSTS`
4. Use environment-specific database credentials
5. Set up SSL/TLS certificates for HTTPS
6. Configure proper backup strategy for PostgreSQL volumes
7. Use Docker secrets or external secret management
8. Set resource limits in `docker-compose.yml`
9. Use production-grade WSGI server (already using Gunicorn)
10. Configure log rotation

## Volumes

Docker Compose creates a volume for PostgreSQL data:

- `postgres_data`: Persistent database storage

To backup the database:

```bash
docker compose exec postgres pg_dump -U postgres email_validator > backup.sql
```

To restore:

```bash
docker compose exec -T postgres psql -U postgres email_validator < backup.sql
```

