select
    c.customer_id,
    c.customer_name,
    c.city,
    count(o.order_id) as total_orders,
    coalesce(sum(o.amount), 0) as total_amount
from {{ ref('stg_customers') }} c
left join {{ ref('stg_orders') }} o
    on c.customer_id = o.customer_id
group by c.customer_id, c.customer_name, c.city