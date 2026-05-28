#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="/var/www/html/projects/mailmerit"
SERVICES=(web validator frontend celery_worker celery_beat nginx)

echo "==> Starting deployment in ${PROJECT_DIR}"
cd "${PROJECT_DIR}"

echo "==> Pulling latest code"
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  if git rev-parse --abbrev-ref --symbolic-full-name "@{u}" >/dev/null 2>&1; then
    git pull
  else
    echo "WARNING: No upstream configured for current branch, skipping git pull."
  fi
else
  echo "WARNING: Not a git repository, skipping git pull."
fi

echo "==> Building and restarting services"
docker compose up -d --build "${SERVICES[@]}"

echo "==> Restarting nginx to refresh upstream container IPs"
docker compose restart nginx

echo "==> Applying Django migrations"
docker compose exec -T web python manage.py migrate

echo "==> Collecting Django static files"
docker compose exec -T web python manage.py collectstatic --noinput

echo "==> Current service status"
docker compose ps

echo "==> Last logs (web/validator/nginx)"
docker compose logs --tail=80 web
docker compose logs --tail=80 validator
docker compose logs --tail=80 nginx

echo "==> HTTP checks"
curl -I --max-time 20 https://mailmerit.com
curl -sS -X POST https://mailmerit.com/validate \
  -H "Content-Type: application/json" \
  -d '{"email":"test@gmail.com"}'
echo

echo "==> Deployment finished successfully"
