import sqlite3


class DatabaseManager:

    def __init__(self, db_name="sales.db"):
        self.conn = sqlite3.connect(db_name)

    def save_data(self, orders_df, users_df):

        orders_df.to_sql(
            "orders",
            self.conn,
            if_exists="replace",
            index=False
        )

        users_df.to_sql(
            "users",
            self.conn,
            if_exists="replace",
            index=False
        )

        print("Data saved successfully.")

    def run_query(self, query):

        cursor = self.conn.cursor()
        cursor.execute(query)

        results = cursor.fetchall()

        for row in results:
            print(row)

        return results

    def close(self):
        self.conn.close()