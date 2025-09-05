select
    count(distinct order_id) as nb_commandes,
    count(distinct customer_id) as nb_clients
from {{ ref('int_commandes_clients') }}