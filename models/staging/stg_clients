{{ config(materialized='view') }}

select
    cast(customer_id as string) as customer_id,
    customer_city,
    customer_state
from {{ source('raw_data', 'olist_custumer') }}
