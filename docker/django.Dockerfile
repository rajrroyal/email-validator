FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements /tmp/requirements
RUN pip install --upgrade pip && pip install -r /tmp/requirements/django.txt

ENV DJANGO_SETTINGS_MODULE=config.settings

COPY . /app

RUN python manage.py collectstatic --noinput

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]


