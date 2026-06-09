import pandas as pd

from cleaner import DataCleaner
from database import DatabaseManager
from analyzer import Analyzer
from visualizer import Visualizer
from logger_config import logger


orders = pd.read_csv("orders.csv")
users = pd.read_csv("users.csv")

logger.info("CSV files loaded")

cleaner = DataCleaner()

orders = cleaner.clean_orders(orders)
users = cleaner.clean_users(users)

logger.info("Data cleaned")

orders.to_csv("cleaned_orders.csv", index=False, encoding="utf-8-sig")
users.to_csv("cleaned_users.csv", index=False, encoding="utf-8-sig")

logger.info("Cleaned CSV files saved")

db = DatabaseManager()

db.save_data(orders, users)

logger.info("Data saved to database")

analyzer = Analyzer()

print("\nSales By Category")
print(analyzer.sales_by_category())

print("\nTop Products")
print(analyzer.top_products())

print("\nTop Customers")
print(analyzer.top_customers())

print("\nMonthly Sales")
print(analyzer.monthly_sales())

logger.info("Analysis completed")

visualizer = Visualizer()

visualizer.plot_city_sales()
visualizer.plot_category_sales()
visualizer.plot_monthly_sales()
visualizer.plot_customer_orders()
visualizer.plot_signup_behavior()

logger.info("Charts generated")

analyzer.close()
db.close()

print("\nProject Finished Successfully")