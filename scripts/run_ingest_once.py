"""Lance une ingestion ponctuelle (usage local ou docker compose run)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ingest.flow import crypto_snapshot_flow


if __name__ == "__main__":
    n = crypto_snapshot_flow()
    print(f"snapshot ecrit : {n} lignes")
