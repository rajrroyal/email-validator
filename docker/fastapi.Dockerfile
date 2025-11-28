FROM python:3.12-slim

WORKDIR /app

COPY requirements /tmp/requirements
RUN pip install --upgrade pip && pip install -r /tmp/requirements/fastapi.txt

# Copy entire project so Django can be initialized
COPY . /app

CMD ["uvicorn", "fastapi_service.main:app", "--host", "0.0.0.0", "--port", "8000"]


