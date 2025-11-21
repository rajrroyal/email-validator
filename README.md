# Email Validation SaaS

Comprehensive credit-based email validation platform built with Django and FastAPI.

## Architecture

- **Django** (`config/`, `apps/`): dashboard UI, billing, wallets, API orchestration.
- **FastAPI** (`fastapi_service/`): performs deep validation (syntax, DNS, SMTP).
- **Celery + Redis**: async tasks for heavy work and maintenance.
- **PostgreSQL**: primary database.
- **Stripe/Razorpay**: one-time credit pack purchases.
- **Docker Compose**: orchestrates services (`web`, `validator`, `celery_worker`, `celery_beat`, `redis`, `postgres`, `nginx`).

## Key Paths

- Django models: `apps/users/models.py`, `apps/billing/models.py`, `apps/validation/models.py`.
- Dashboard templates: `templates/dashboard/`.
- FastAPI engine: `fastapi_service/`.
- Tests: `tests/django/`, `tests/fastapi/`.

## Quickstart

1. `cp env.example .env` and update secrets.
2. `docker compose build`.
3. `docker compose run web python manage.py migrate`.
4. `docker compose run web python manage.py createsuperuser`.
5. `docker compose up -d web validator celery_worker celery_beat redis postgres nginx`.
6. Dashboard: `http://localhost`, FastAPI docs: `http://localhost:8001/docs`.
7. Buy credits via dashboard buy page (Stripe test keys). Wait for webhook to update wallet.
8. Test API usage:
   ```bash
   curl -H "Authorization: Bearer <jwt>" \
        -H "X-API-Key: prefix.secret" \
        -d '{"email":"user@example.com","ip_address":"8.8.8.8"}' \
        http://localhost/api/validate/
   ```
9. Run tests: `docker compose run web pytest tests/django`, `docker compose run validator pytest tests/fastapi`.


