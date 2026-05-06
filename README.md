# Crypto Pipeline

Pipeline ELT moderne qui ingere les **top 100 cryptos** depuis l API publique CoinGecko, les stocke dans Postgres, les transforme avec **dbt**, et expose le resultat dans **Metabase**. Le tout orchestre avec **Prefect** et conteneurise avec **Docker Compose**.

## Architecture

```
CoinGecko API (free tier, sans cle)
        |
        v
[ Prefect flow ]                        toutes les 5 min
        |
        v
[ PostgreSQL ]   schema raw.coin_snapshots
        |
        v
[ dbt staging ] stg_coin_snapshots
        |
        v
[ dbt marts ]   mart_top_movers, mart_volatility, mart_coin_daily
        |
        v
[ Metabase ]    dashboard live (http://localhost:3000)
```

## Stack

| Couche | Tech |
|---|---|
| Ingestion | Python + `requests` + Prefect |
| Stockage | PostgreSQL 16 |
| Transformation | dbt-core 1.7 (postgres adapter) |
| Visualisation | Metabase |
| Orchestration | Prefect (flow + retries) |
| Infrastructure | Docker Compose |
| Tests | pytest + dbt tests |
| CI | GitHub Actions (lint + tests + dbt build) |

## Pre-requis

- Docker Desktop (`docker --version` doit fonctionner)
- Python 3.10+ (uniquement si tu veux faire tourner les tests / Prefect localement)

## Demarrage rapide

```bash
git clone https://github.com/Imma0812/crypto-pipeline.git
cd crypto-pipeline
cp .env.example .env

# 1. monte postgres + metabase
make up

# 2. premiere ingestion (top 100 cryptos)
make ingest

# 3. genere un mini historique (6 snapshots espaces de 1 min)
make seed

# 4. build dbt (staging + marts + tests)
make dbt

# 5. dashboard metabase
open http://localhost:3000
```

## Structure

```
crypto-pipeline/
|-- docker-compose.yml
|-- Dockerfile
|-- Makefile
|-- requirements.txt
|-- .env.example
|-- ingest/
|   |-- client.py        # client CoinGecko (rate limit, retry)
|   |-- storage.py       # mapping + insert vers postgres
|   |-- flow.py          # flow Prefect
|   `-- config.py        # variables d environnement
|-- dbt/
|   |-- dbt_project.yml
|   |-- profiles.yml
|   `-- models/
|       |-- sources.yml          # raw.coin_snapshots
|       |-- staging/
|       |   `-- stg_coin_snapshots.sql
|       `-- marts/
|           |-- mart_top_movers.sql
|           |-- mart_coin_daily.sql
|           `-- mart_volatility.sql
|-- sql/
|   `-- init.sql         # schema + table raw + index
|-- scripts/
|   |-- run_ingest_once.py
|   `-- seed_history.py
|-- tests/
|   |-- test_client.py
|   `-- test_storage.py
`-- .github/
    `-- workflows/ci.yml
```

## Modeles dbt

| Modele | Type | Ce qu il fait |
|---|---|---|
| `stg_coin_snapshots` | view | cast + uppercase symbol + filtre nulls |
| `mart_top_movers` | table | top gainers / losers 24h (snapshot le plus recent par coin) |
| `mart_coin_daily` | table | agregation journaliere : avg/min/max price, volume |
| `mart_volatility` | table | volatilite (stddev pct_change_24h) par coin |

## Tests

### Python

```bash
pytest tests/ -q
```

Couvre :
- pagination / fallback du client CoinGecko
- mapping CoinGecko -> ligne Postgres
- gestion des champs manquants

### dbt

```bash
make dbt-test
```

Tests integres dans les `*_schema.yml` :
- `unique` et `not_null` sur les cles
- presence des sources

## CI

A chaque push sur `main` ou PR, GitHub Actions :
1. installe les deps Python et lance `pytest`
2. monte un Postgres en service, joue `init.sql`, parse et build le projet dbt

Voir `.github/workflows/ci.yml`.

## Source

[CoinGecko Public API](https://www.coingecko.com/en/api) - gratuit, sans cle pour le tier free, ~30 appels par minute.

## Licence

MIT
