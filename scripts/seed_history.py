"""Backfill : appelle plusieurs fois le flow pour generer un historique minimal.

Utile au premier demarrage du dashboard pour avoir des series temporelles
non vides. Ne remplace PAS un vrai historique : pour ca il faut soit attendre
que le scheduler tourne, soit utiliser l endpoint /coins/{id}/market_chart
de CoinGecko (autre ticket).
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ingest.flow import crypto_snapshot_flow


N_RUNS = 6
DELAY_SECONDS = 60  # une minute entre chaque snapshot


if __name__ == "__main__":
    for i in range(1, N_RUNS + 1):
        print(f"[{i}/{N_RUNS}] snapshot")
        crypto_snapshot_flow()
        if i < N_RUNS:
            time.sleep(DELAY_SECONDS)
    print("seed termine")
