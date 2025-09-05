{{ config(materialized='view') }}

select
    cast(order_id as string) as order_id,
    cast(customer_id as string) as customer_id,
    order_purchase_timestamp
from {{ source('raw_data', 'olist_orders') }}