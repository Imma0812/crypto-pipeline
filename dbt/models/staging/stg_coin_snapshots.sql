-- nettoie la source raw : casts, deduplication, normalisation des symboles
with src as (

    select * from {{ source('raw', 'coin_snapshots') }}

),

deduped as (

    select
        id,
        coin_id,
        upper(symbol)                          as symbol,
        name,
        current_price::numeric                 as price,
        market_cap::numeric                    as market_cap,
        market_cap_rank                        as rank,
        total_volume::numeric                  as volume_24h,
        high_24h::numeric                      as high_24h,
        low_24h::numeric                       as low_24h,
        price_change_pct_24h::numeric          as pct_change_24h,
        circulating_supply::numeric            as circulating_supply,
        ath::numeric                           as ath,
        ath_change_pct::numeric                as ath_change_pct,
        last_updated,
        snapshot_at
    from src
    where coin_id is not null

)

select * from deduped
