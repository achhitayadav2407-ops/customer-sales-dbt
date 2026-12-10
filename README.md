# Customer Sales dbt Project

Python data extract , upload extracted data in DuckDB warehouse,
then in DBT transform the data and a make customer summary.

## Flow
extract.py -> warehouse.duckdb (raw) -> dbt models -> customer_summary

## Models
- stg_customers:  trim name, email lower
- stg_orders: remove orders where amount is wrong
- customer_summary: Using LEFT JOIN create customer total order and  amount

## Run
python extract.py
cd customer_sale
dbt build
