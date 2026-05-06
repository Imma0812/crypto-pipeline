"""Client minimal pour l API CoinGecko (free tier, sans cle)."""
from __future__ import annotations

import time
from typing import Iterable

import requests


class CoinGeckoClient:
    def __init__(self, base_url: str, vs_currency: str = "eur", timeout: int = 15):
        self.base_url = base_url.rstrip("/")
        self.vs_currency = vs_currency
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "crypto-pipeline/0.1"})

    def get_markets(self, top_n: int = 100, page_size: int = 250) -> list[dict]:
        """Top n cryptos par market cap. Page automatiquement si top_n > 250."""
        out: list[dict] = []
        per_page = min(page_size, top_n)
        page = 1
        while len(out) < top_n:
            params = {
                "vs_currency": self.vs_currency,
                "order": "market_cap_desc",
                "per_page": per_page,
                "page": page,
                "price_change_percentage": "24h",
            }
            data = self._get("/coins/markets", params)
            if not data:
                break
            out.extend(data)
            if len(data) < per_page:
                break
            page += 1
            time.sleep(1.2)  # respect rate limit free tier
        return out[:top_n]

    def _get(self, path: str, params: dict | None = None) -> list[dict]:
        url = f"{self.base_url}{path}"
        resp = self.session.get(url, params=params, timeout=self.timeout)
        if resp.status_code == 429:
            # rate limit : on attend et on retente une fois
            time.sleep(5)
            resp = self.session.get(url, params=params, timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()
