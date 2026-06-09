import pandas as pd

class DataCleaner:

    def clean_orders(self, df):

        before = len(df)

        df = df.drop_duplicates()

        duplicates_removed = before - len(df)

        print(f"Duplicates removed: {duplicates_removed}")

        df = df.dropna()

        rows_removed = before - duplicates_removed - len(df)

        print(f"Rows removed: {rows_removed}")

        df["price"] = df["price"].abs()

        df["order_date"] = pd.to_datetime(
            df["order_date"],
            errors="coerce"
        )

        df = df.dropna()

        return df

    def clean_users(self, df):

        df = df.drop_duplicates()

        df = df.dropna()

        df["signup_date"] = pd.to_datetime(
            df["signup_date"],
            errors="coerce"
        )

        df = df.dropna()

        return df