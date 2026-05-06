"""Tests sur le mapping et l ecriture en base."""
from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ingest.storage import COLUMNS, map_row


def test_map_row_renvoie_toutes_les_colonnes() -> None:
    item = {
        "id": "bitcoin",
        "symbol": "btc",
        "name": "Bitcoin",
        "current_price": 50000,
        "market_cap": 900_000_000_000,
        "market_cap_rank": 1,
        "total_volume": 30_000_000_000,
        "high_24h": 51000,
        "low_24h": 49000,
        "price_change_24h": 500,
        "price_change_percentage_24h": 1.0,
        "circulating_supply": 19_000_000,
        "total_supply": 21_000_000,
        "ath": 69000,
        "ath_change_percentage": -27.5,
        "last_updated": "2025-01-01T00:00:00Z",
    }
    snap = datetime(2025, 1, 1, tzinfo=timezone.utc)
    row = map_row(item, snap)

    assert set(row.keys()) == set(COLUMNS)
    assert row["coin_id"] == "bitcoin"
    assert row["symbol"] == "btc"
    assert row["price_change_pct_24h"] == 1.0
    assert row["snapshot_at"] == snap


def test_map_row_gere_les_champs_manquants() -> None:
    item = {"id": "x", "symbol": "x", "name": "X"}
    row = map_row(item, datetime.now(timezone.utc))
    assert row["coin_id"] == "x"
    assert row["current_price"] is None
    assert row["ath"] is None
