FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY scripts scripts
COPY djangoapp djangoapp

RUN useradd --create-home --uid 1000 duser \
    && mkdir -p data/media data/staticfiles \
    && chown -R duser:duser data
USER duser

EXPOSE 8000
CMD ["sh", "scripts/iniciar.sh"]
