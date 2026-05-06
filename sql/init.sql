-- init schema raw + table principale d ingestion
-- ce fichier est joue automatiquement au premier demarrage du conteneur postgres

CREATE SCHEMA IF NOT EXISTS raw;

CREATE TABLE IF NOT EXISTS raw.coin_snapshots (
    id                BIGSERIAL PRIMARY KEY,
    coin_id           TEXT NOT NULL,
    symbol            TEXT NOT NULL,
    name              TEXT NOT NULL,
    current_price     NUMERIC,
    market_cap        NUMERIC,
    market_cap_rank   INTEGER,
    total_volume      NUMERIC,
    high_24h          NUMERIC,
    low_24h           NUMERIC,
    price_change_24h  NUMERIC,
    price_change_pct_24h NUMERIC,
    circulating_supply NUMERIC,
    total_supply      NUMERIC,
    ath               NUMERIC,
    ath_change_pct    NUMERIC,
    last_updated      TIMESTAMPTZ,
    snapshot_at       TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_coin_snapshots_coin_id   ON raw.coin_snapshots (coin_id);
CREATE INDEX IF NOT EXISTS idx_coin_snapshots_snapshot  ON raw.coin_snapshots (snapshot_at);
