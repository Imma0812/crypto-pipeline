# image utilisee pour les jobs d ingestion et les commandes dbt
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# par defaut, le conteneur execute une ingestion ponctuelle
CMD ["python", "scripts/run_ingest_once.py"]
