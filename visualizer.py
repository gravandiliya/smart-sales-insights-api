import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


class Visualizer:

    def __init__(self):
        os.makedirs("charts", exist_ok=True)

    def plot_city_sales(self):

        conn = sqlite3.connect("sales.db")

        query = """
        SELECT city,
               SUM(price * quantity) AS total_sales
        FROM orders
        GROUP BY city
        ORDER BY total_sales DESC
        LIMIT 5
        """

        df = pd.read_sql_query(query, conn)

        plt.figure(figsize=(8, 5))
        plt.bar(df["city"], df["total_sales"])

        plt.title("Top 5 Cities By Sales")
        plt.xlabel("City")
        plt.ylabel("Sales")

        plt.tight_layout()
        plt.savefig("charts/top_cities.png")
        plt.close()

        conn.close()

    def plot_category_sales(self):

        conn = sqlite3.connect("sales.db")

        query = """
        SELECT category,
               SUM(price * quantity) AS total_sales
        FROM orders
        GROUP BY category
        ORDER BY total_sales DESC
        """

        df = pd.read_sql_query(query, conn)

        plt.figure(figsize=(8, 5))
        plt.bar(df["category"], df["total_sales"])

        plt.title("Sales By Category")
        plt.xlabel("Category")
        plt.ylabel("Sales")

        plt.tight_layout()
        plt.savefig("charts/category_sales.png")
        plt.close()

        conn.close()

    def plot_monthly_sales(self):

        conn = sqlite3.connect("sales.db")

        query = """
        SELECT substr(order_date,1,7) AS month,
               SUM(price * quantity) AS total_sales
        FROM orders
        GROUP BY month
        ORDER BY month
        """
    
        df = pd.read_sql_query(query, conn)

        plt.figure(figsize=(10, 5))
        plt.plot(df["month"], df["total_sales"], marker="o")

        plt.title("Monthly Sales")
        plt.xlabel("Month")
        plt.ylabel("Sales")

        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.savefig("charts/monthly_sales.png")
        plt.close()

    def plot_signup_behavior(self):

        conn = sqlite3.connect("sales.db")

        query = """
        SELECT
            CASE
                WHEN u.signup_date < '2025-01-01'
                THEN 'Before'
                ELSE 'After'
            END AS signup_group,

            COUNT(*) AS total_orders

        FROM users u
        JOIN orders o
            ON u.user_id = o.customer_id

        GROUP BY signup_group
        """

        df = pd.read_sql_query(query, conn)

        plt.figure(figsize=(8, 5))

        plt.bar(
            df["signup_group"],
            df["total_orders"]
        )

        plt.title("Customer Purchase Behavior")
        plt.xlabel("Signup Group")
        plt.ylabel("Orders Count")

        plt.tight_layout()
        plt.savefig("charts/signup_behavior.png")
        plt.close()
    def plot_customer_orders(self):

        conn = sqlite3.connect("sales.db")

        query = """
        SELECT customer_id,
               COUNT(*) AS total_orders
        FROM orders
        GROUP BY customer_id
        ORDER BY total_orders DESC
        LIMIT 10
        """

        df = pd.read_sql_query(query, conn)

        plt.figure(figsize=(10, 5))

        plt.bar(
            df["customer_id"].astype(str),
            df["total_orders"]
        )

        plt.title("Top Customers By Orders")
        plt.xlabel("Customer ID")
        plt.ylabel("Number Of Orders")

        plt.tight_layout()
        plt.savefig("charts/customer_orders.png")
        plt.close()

        conn.close()