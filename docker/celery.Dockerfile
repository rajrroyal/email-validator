FROM python:3.12-slim

WORKDIR /app

COPY requirements /tmp/requirements
RUN pip install --upgrade pip && pip install -r /tmp/requirements/django.txt

COPY . /app

CMD ["celery", "-A", "config.celery", "worker", "-l", "info"]


