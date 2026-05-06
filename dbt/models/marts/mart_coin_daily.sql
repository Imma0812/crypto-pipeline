-- agrege par coin et par jour : prix moyen, min, max, volume cumule
with snaps as (

    select
        coin_id,
        symbol,
        name,
        date_trunc('day', snapshot_at) as snapshot_day,
        price,
        volume_24h,
        market_cap
    from {{ ref('stg_coin_snapshots') }}

)

select
    coin_id,
    symbol,
    name,
    snapshot_day,
    avg(price)        as avg_price,
    min(price)        as min_price,
    max(price)        as max_price,
    avg(volume_24h)   as avg_volume,
    avg(market_cap)   as avg_market_cap,
    count(*)          as n_snapshots
from snaps
group by 1, 2, 3, 4
