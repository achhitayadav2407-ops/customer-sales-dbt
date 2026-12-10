select
    customer_id,
    trim(customer_name) as customer_name,
    city,
    lower(email) as email
from raw.raw_customers