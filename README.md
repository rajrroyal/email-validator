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

### Step-by-Step Setup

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
   - **PostgreSQL** (port 5432)
   - **Redis** (port 6379)
   - **Django** (web service)
   - **FastAPI** (validator service, port 8001)
   - **Celery Worker** (background tasks)
   - **Celery Beat** (scheduled tasks)
   - **React Frontend** (port 3000)
   - **Nginx** (port 80, reverse proxy)

6. **Access the application:**
   - **Frontend (React)**: http://localhost:3000
   - **Via Nginx**: http://localhost (proxies to frontend)
   - **Django Admin**: http://localhost/admin/
   - **FastAPI Docs**: http://localhost:8001/docs
   - **FastAPI via Nginx**: http://localhost/validate, http://localhost/auth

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

### Useful Docker Commands

```bash
# View logs
docker compose logs -f

# View logs for specific service
docker compose logs -f frontend
docker compose logs -f validator
docker compose logs -f web

# Stop all services
docker compose down

# Stop and remove volumes (clears database)
docker compose down -v

# Rebuild a specific service
docker compose build frontend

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
curl -X POST http://localhost:8001/validate \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com"}'
```

**Via Nginx proxy:**
```bash
curl -X POST http://localhost/validate \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com"}'
```

**Signup:**
```bash
curl -X POST http://localhost:8001/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"secret123","name":"John Doe"}'
```

**Login:**
```bash
curl -X POST http://localhost:8001/auth/login \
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

## Domain Configuration

To point a domain to your email-validator application:

### Step 1: Configure DNS

Point your domain's A record to your server's IP address:

- **Type**: A
- **Name**: @ (or leave blank for root domain) and `www` (for www subdomain)
- **Value**: Your server's public IP address
- **TTL**: 3600 (or your preferred value)

Example DNS records:
```
A     @         123.45.67.89
A     www       123.45.67.89
```

### Step 2: Update Nginx Configuration

1. **For HTTP only**, edit `nginx/default.conf`:
   - Replace `server_name _;` with your domain name(s):
   ```nginx
   server_name example.com www.example.com;
   ```

2. **For HTTPS (recommended for production)**:

   **Option A: Using Let's Encrypt (Free SSL)**
   
   ```bash
   # Install certbot on your host machine
   sudo apt-get update
   sudo apt-get install certbot python3-certbot-nginx
   
   # Stop nginx container temporarily
   docker compose stop nginx
   
   # Run certbot (replace example.com with your domain)
   sudo certbot certonly --standalone -d example.com -d www.example.com
   
   # Certificates will be saved to /etc/letsencrypt/live/example.com/
   ```

   **Option B: Using your own SSL certificates**
   
   Place your SSL certificates on the host machine and mount them in docker-compose.yml

   Update `docker-compose.yml` to mount SSL certificates:
   ```yaml
   nginx:
     image: nginx:1.25
     ports:
       - "80:80"
       - "443:443"
     volumes:
       - ./nginx/default.conf:/etc/nginx/conf.d/default.conf
       - ./nginx/ssl.conf:/etc/nginx/conf.d/ssl.conf
       - /etc/letsencrypt:/etc/letsencrypt:ro  # For Let's Encrypt
       # OR for custom certificates:
       # - ./nginx/ssl:/etc/nginx/ssl:ro
     depends_on:
       - web
       - validator
       - frontend
   ```

   Create `nginx/ssl.conf` based on `nginx/ssl.conf.example`:
   ```bash
   cp nginx/ssl.conf.example nginx/ssl.conf
   # Edit nginx/ssl.conf and update:
   # - server_name with your domain
   # - SSL certificate paths
   ```

### Step 3: Update Environment Variables

Update your `.env` file to include your domain in `ALLOWED_HOSTS`:

```bash
# Replace example.com with your actual domain
ALLOWED_HOSTS=example.com,www.example.com,your-server-ip
DEBUG=0  # Set to 0 for production
```

The application reads `ALLOWED_HOSTS` from the environment variable (comma-separated list), so no code changes are needed.

### Step 4: Restart Services

```bash
docker compose restart nginx
# Or rebuild if you made significant changes
docker compose up -d --build nginx
```

### Step 5: Verify

- Visit your domain in a browser: `http://example.com` (or `https://example.com` if using SSL)
- Check that all routes work: frontend, `/admin/`, `/api/`, `/validate`

### Troubleshooting

- **Domain not resolving**: Wait for DNS propagation (can take up to 48 hours, usually faster)
- **502 Bad Gateway**: Ensure all backend services are running (`docker compose ps`)
- **SSL errors**: Verify certificate paths and permissions are correct
- **Mixed content warnings**: Ensure `X-Forwarded-Proto` header is set correctly in nginx config

## Environment Variables

Key variables in `.env`:

- `DAILY_VALIDATION_LIMIT`: Daily free validations per user/IP (default: 10)
- `API_SHARED_SECRET`: Secret for FastAPI internal endpoints
- `POSTGRES_HOST`: Database host (use `postgres` in Docker)
- `REDIS_URL`: Redis connection URL
- `DJANGO_SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (1 for development)


