import duckdb

con = duckdb.connect("warehouse.duckdb")
con.execute("CREATE SCHEMA IF NOT EXISTS raw")

con.execute("""
CREATE OR REPLACE TABLE raw.raw_customers AS
SELECT * FROM (VALUES
    (1, ' Achhita Yadav ', 'Bhopal', 'ACHHITA@GMAIL.COM'),
    (2, 'Rahul Sharma', 'Indore', 'rahul@gmail.com'),
    (3, 'Priya Singh', 'Delhi', 'priya@gmail.com')
) AS t(customer_id, customer_name, city, email)
""")

con.execute("""
CREATE OR REPLACE TABLE raw.raw_orders AS
SELECT * FROM (VALUES
    (101, 1, 5000, DATE '2026-12-01'),
    (102, 1, 3000, DATE '2026-12-05'),
    (103, 2, 7500, DATE '2026-12-07')
) AS t(order_id, customer_id, amount, order_date)
""")

print(con.execute("SELECT * FROM raw.raw_customers").fetchall())
print("Warehouse ready")
con.close()