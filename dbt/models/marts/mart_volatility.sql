-- volatilite simple par coin : ecart type du prix sur tous les snapshots disponibles
-- proxy : utilise stddev du pourcentage de variation 24h
with latest_pct as (

    select
        coin_id,
        symbol,
        name,
        snapshot_at,
        pct_change_24h
    from {{ ref('stg_coin_snapshots') }}
    where pct_change_24h is not null

)

select
    coin_id,
    symbol,
    name,
    count(*)               as n_observations,
    avg(pct_change_24h)    as avg_pct_change_24h,
    stddev(pct_change_24h) as std_pct_change_24h,
    max(snapshot_at)       as last_snapshot_at
from latest_pct
group by 1, 2, 3
having count(*) >= 1
order by stddev(pct_change_24h) desc nulls last
