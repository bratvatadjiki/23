FROM python:3.11-slim

WORKDIR /app
COPY apps/backend/pyproject.toml /app/pyproject.toml
RUN pip install --no-cache-dir -U pip && pip install --no-cache-dir -e /app
COPY apps/backend /app
COPY apps/worker /worker
ENV PYTHONPATH=/app:/worker
CMD ['python', '/worker/entrypoint.py']
