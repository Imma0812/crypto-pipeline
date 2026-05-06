"""Tests sur le client CoinGecko (sans appel reseau)."""
from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ingest.client import CoinGeckoClient


def _fake_resp(payload: list[dict], status: int = 200) -> MagicMock:
    resp = MagicMock()
    resp.status_code = status
    resp.json.return_value = payload
    resp.raise_for_status = MagicMock()
    return resp


def test_get_markets_returns_top_n() -> None:
    client = CoinGeckoClient("https://api.coingecko.com/api/v3")
    payload = [{"id": f"c{i}"} for i in range(5)]

    with patch.object(client.session, "get", return_value=_fake_resp(payload)) as mock_get:
        out = client.get_markets(top_n=5)

    assert len(out) == 5
    mock_get.assert_called_once()


def test_get_markets_pagine_si_plus_de_250() -> None:
    client = CoinGeckoClient("https://api.coingecko.com/api/v3")
    page1 = [{"id": f"c{i}"} for i in range(250)]
    page2 = [{"id": f"d{i}"} for i in range(50)]

    side = [_fake_resp(page1), _fake_resp(page2)]
    with patch.object(client.session, "get", side_effect=side):
        out = client.get_markets(top_n=300, page_size=250)

    assert len(out) == 300
    assert out[0]["id"] == "c0"
    assert out[-1]["id"] == "d49"


def test_get_markets_arrete_quand_api_renvoie_vide() -> None:
    client = CoinGeckoClient("https://api.coingecko.com/api/v3")
    with patch.object(client.session, "get", return_value=_fake_resp([])):
        out = client.get_markets(top_n=10)
    assert out == []
