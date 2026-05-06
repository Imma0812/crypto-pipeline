"""Flow Prefect : fetch CoinGecko + insert Postgres."""
from __future__ import annotations

from prefect import flow, get_run_logger, task

from ingest.client import CoinGeckoClient
from ingest.config import Config, load_config
from ingest.storage import get_engine, insert_snapshots


@task(retries=3, retry_delay_seconds=10)
def fetch_top_markets(cfg: Config) -> list[dict]:
    client = CoinGeckoClient(cfg.coingecko_url, cfg.vs_currency)
    return client.get_markets(top_n=cfg.top_n)


@task
def write_to_postgres(cfg: Config, items: list[dict]) -> int:
    engine = get_engine(cfg.database_url)
    return insert_snapshots(engine, items)


@flow(name="crypto-snapshot")
def crypto_snapshot_flow() -> int:
    """Prend un snapshot des top cryptos et l ecrit dans raw.coin_snapshots."""
    log = get_run_logger()
    cfg = load_config()
    items = fetch_top_markets(cfg)
    log.info("recupere %s cryptos depuis coingecko", len(items))
    n = write_to_postgres(cfg, items)
    log.info("inseres %s lignes dans raw.coin_snapshots", n)
    return n


if __name__ == "__main__":
    crypto_snapshot_flow()
