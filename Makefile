# raccourcis pour les commandes les plus courantes
.PHONY: up down logs ingest dbt dbt-test test fmt lint clean

up:
	docker compose up -d postgres metabase

down:
	docker compose down

logs:
	docker compose logs -f

ingest:
	docker compose run --rm ingest python scripts/run_ingest_once.py

seed:
	docker compose run --rm ingest python scripts/seed_history.py

dbt:
	docker compose run --rm dbt build

dbt-test:
	docker compose run --rm dbt test

dbt-docs:
	docker compose run --rm -p 8080:8080 dbt sh -c "dbt docs generate && dbt docs serve --port 8080"

test:
	pytest tests/ -q -p no:cacheprovider

clean:
	docker compose down -v
	rm -rf dbt/target dbt/dbt_packages dbt/logs
