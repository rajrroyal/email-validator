FROM python:3.12-slim

WORKDIR /app

COPY requirements /tmp/requirements
RUN pip install --upgrade pip && pip install -r /tmp/requirements/fastapi.txt

COPY fastapi_service /app/fastapi_service

CMD ["uvicorn", "fastapi_service.main:app", "--host", "0.0.0.0", "--port", "8000"]


