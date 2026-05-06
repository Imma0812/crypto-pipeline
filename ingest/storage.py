"""Ecriture des snapshots CoinGecko vers Postgres."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Iterable

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


COLUMNS = [
    "coin_id",
    "symbol",
    "name",
    "current_price",
    "market_cap",
    "market_cap_rank",
    "total_volume",
    "high_24h",
    "low_24h",
    "price_change_24h",
    "price_change_pct_24h",
    "circulating_supply",
    "total_supply",
    "ath",
    "ath_change_pct",
    "last_updated",
    "snapshot_at",
]


def get_engine(database_url: str) -> Engine:
    return create_engine(database_url, pool_pre_ping=True)


def map_row(item: dict, snapshot_at: datetime) -> dict:
    """Mappe un objet CoinGecko vers une ligne raw.coin_snapshots."""
    return {
        "coin_id": item.get("id"),
        "symbol": item.get("symbol"),
        "name": item.get("name"),
        "current_price": item.get("current_price"),
        "market_cap": item.get("market_cap"),
        "market_cap_rank": item.get("market_cap_rank"),
        "total_volume": item.get("total_volume"),
        "high_24h": item.get("high_24h"),
        "low_24h": item.get("low_24h"),
        "price_change_24h": item.get("price_change_24h"),
        "price_change_pct_24h": item.get("price_change_percentage_24h"),
        "circulating_supply": item.get("circulating_supply"),
        "total_supply": item.get("total_supply"),
        "ath": item.get("ath"),
        "ath_change_pct": item.get("ath_change_percentage"),
        "last_updated": item.get("last_updated"),
        "snapshot_at": snapshot_at,
    }


def insert_snapshots(engine: Engine, items: Iterable[dict]) -> int:
    """Insere les snapshots et renvoie le nombre de lignes ecrites."""
    snapshot_at = datetime.now(timezone.utc)
    rows = [map_row(item, snapshot_at) for item in items]
    if not rows:
        return 0

    placeholders = ", ".join(f":{c}" for c in COLUMNS)
    columns = ", ".join(COLUMNS)
    stmt = text(
        f"INSERT INTO raw.coin_snapshots ({columns}) VALUES ({placeholders})"
    )

    with engine.begin() as conn:
        conn.execute(stmt, rows)
    return len(rows)
