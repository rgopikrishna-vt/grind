# Production image for Fly.io (see fly.toml and DEPLOY_FLY.md).
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app ./app
COPY topics ./topics
COPY wsgi.py .

# Run as an unprivileged user; it owns the app's instance/ folder.
RUN useradd --create-home --uid 1000 grind && mkdir -p instance && chown grind:grind instance
USER grind

# The deployed commit, served at /version. Passed by deploy-fly.yml (or `fly deploy --build-arg`).
ARG GIT_COMMIT=unknown
ARG BUILD_TIME=unknown
ENV GIT_COMMIT=$GIT_COMMIT BUILD_TIME=$BUILD_TIME

ENV PORT=8080
EXPOSE 8080
# --preload creates the tables once before the workers fork (safe on Linux).
CMD exec gunicorn wsgi:app --preload --workers 2 --bind 0.0.0.0:$PORT --access-logfile - --timeout 60
