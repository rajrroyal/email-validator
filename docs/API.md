# API Documentation

## Authentication

- `Authorization: Bearer <jwt>` issued by Django.
- `X-API-Key: <prefix>.<secret>` unique per user.
- FastAPI microservice additionally requires `X-API-Secret` (shared secret).

## Endpoints

### POST /api/validate/
Request:
```json
{
  "email": "test@example.com",
  "ip_address": "203.0.113.5",
  "async_mode": false
}
```
Response:
```json
{
  "syntax_valid": true,
  "mx_records": ["mx1.example.com"],
  "smtp_connect": true,
  "inbox_exists": true,
  "catch_all_detected": false,
  "disposable": false,
  "domain_age_days": 4300,
  "smtp_logs": "mx1.example.com: 250 OK",
  "deliverability_score": 92,
  "final_status": "valid"
}
```

Errors:
- `402` insufficient credits
- `429` rate limit

### FastAPI /validate-email
OpenAPI auto-generated at `http://localhost:8001/docs`.


