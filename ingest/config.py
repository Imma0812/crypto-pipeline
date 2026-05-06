"""Config centralisee : variables d environnement + url postgres."""
from __future__ import annotations

import os
from dataclasses import dataclass

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass


@dataclass(frozen=True)
class Config:
    pg_user: str
    pg_password: str
    pg_db: str
    pg_host: str
    pg_port: str
    coingecko_url: str
    vs_currency: str
    top_n: int

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.pg_user}:{self.pg_password}"
            f"@{self.pg_host}:{self.pg_port}/{self.pg_db}"
        )


def load_config() -> Config:
    return Config(
        pg_user=os.getenv("POSTGRES_USER", "crypto"),
        pg_password=os.getenv("POSTGRES_PASSWORD", "crypto"),
        pg_db=os.getenv("POSTGRES_DB", "crypto"),
        pg_host=os.getenv("POSTGRES_HOST", "localhost"),
        pg_port=os.getenv("POSTGRES_PORT", "5432"),
        coingecko_url=os.getenv("COINGECKO_BASE_URL", "https://api.coingecko.com/api/v3"),
        vs_currency=os.getenv("COINGECKO_VS_CURRENCY", "eur"),
        top_n=int(os.getenv("COINGECKO_TOP_N", "100")),
    )
