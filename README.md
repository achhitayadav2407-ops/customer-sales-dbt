# Customer Sales dbt Project

Python se data extract karke DuckDB warehouse me dala,
fir dbt se transform karke customer summary banayi.

## Flow
extract.py -> warehouse.duckdb (raw) -> dbt models -> customer_summary

## Models
- stg_customers: naam trim, email lower
- stg_orders: galat amount wale order hataye
- customer_summary: LEFT JOIN se har customer ka total order aur amount

## Run
python extract.py
cd customer_sale
dbt build