# System Architecture

```
Users ──HTTPS──> Nginx
                 ├─> Django Web (dashboard, billing, JWT auth)
                 └─> FastAPI Validator (email engine)

Django ↔ PostgreSQL (auth, wallets, logs)
Django ↔ Redis (cache, rate limits)
Django ↔ Celery Workers → Redis broker

FastAPI ↔ Redis (rate limit, cache)
FastAPI ↔ Celery Workers (heavy SMTP tasks)
Stripe/Razorpay Webhooks → Django billing
```

- `apps/dashboard`: session-powered UI.
- `apps/billing`: credit packs, wallet, webhooks.
- `apps/api`: JWT + API key protected endpoint bridging to FastAPI.
- `apps/validation`: domain intelligence, Celery tasks, logs.
- `fastapi_service`: synchronous checks (syntax/DNS) + optional async Celery offload.

Infrastructure components run via `docker-compose.yml`.


