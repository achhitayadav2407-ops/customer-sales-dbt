select
    order_id,
    customer_id,
    amount,
    order_date
from raw.raw_orders
where amount > 0