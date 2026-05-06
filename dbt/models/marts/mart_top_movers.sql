-- top gainers et losers sur les dernieres 24h
-- on prend le snapshot le plus recent par coin et on classe par pct_change_24h
with latest as (

    select *,
           row_number() over (
               partition by coin_id
               order by snapshot_at desc
           ) as rn
    from {{ ref('stg_coin_snapshots') }}

)

select
    coin_id,
    symbol,
    name,
    rank,
    price,
    pct_change_24h,
    market_cap,
    volume_24h,
    snapshot_at
from latest
where rn = 1
order by pct_change_24h desc nulls last
