{{ config(materialized='view') }}

select
    cast(product_id as string) as product_id,
    product_category_name
from {{ source('raw_data', 'olist_products') }}
