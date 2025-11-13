# Simple Dockerfile for the mock Flask login server
# Builds a small image and runs the app with gunicorn

FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install build dependencies and clean up to keep image small
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
  && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir gunicorn

# Copy application
COPY . /app

EXPOSE 8000

# Run with gunicorn binding to all interfaces on port 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "server:app", "--workers", "2", "--threads", "4"]
