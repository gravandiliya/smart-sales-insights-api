import pandas as pd
import sqlite3


class Analyzer:

    def __init__(self):
        self.conn = sqlite3.connect("sales.db")

    def sales_by_category(self):

        query = """
        SELECT category,
               SUM(price * quantity) AS total_sales
        FROM orders
        GROUP BY category
        ORDER BY total_sales DESC
        """

        return pd.read_sql_query(query, self.conn)

    def top_products(self):

        query = """
        SELECT product,
               SUM(quantity) AS total_quantity
        FROM orders
        GROUP BY product
        ORDER BY total_quantity DESC
        LIMIT 10
        """

        return pd.read_sql_query(query, self.conn)

    def top_customers(self):

        query = """
        SELECT customer_id,
               COUNT(*) AS total_orders
        FROM orders
        GROUP BY customer_id
        ORDER BY total_orders DESC
        LIMIT 10
        """

        return pd.read_sql_query(query, self.conn)

    def monthly_sales(self):

        query = """
        SELECT substr(order_date,1,7) AS month,
               SUM(price * quantity) AS total_sales
        FROM orders
        GROUP BY month
        ORDER BY month
        """

        return pd.read_sql_query(query, self.conn)

    def signup_behavior(self):

        query = """
        SELECT
            CASE
                WHEN u.signup_date < '2025-01-01'
                THEN 'Before'
                ELSE 'After'
            END AS signup_group,
            COUNT(o.order_id) AS total_orders
        FROM users u
        JOIN orders o
            ON u.user_id = o.customer_id
        GROUP BY signup_group
        """

        return pd.read_sql_query(query, self.conn)

    def close(self):
        self.conn.close()