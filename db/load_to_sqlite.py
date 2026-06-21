import sqlite3
import pandas as pd

conn = sqlite3.connect("db/saas_analytics.db")

pd.read_csv("data/customers.csv").to_sql("customers", conn, if_exists="replace", index=False)
pd.read_csv("data/subscriptions.csv").to_sql("subscriptions", conn, if_exists="replace", index=False)
pd.read_csv("data/usage_logs.csv").to_sql("usage_logs", conn, if_exists="replace", index=False)

conn.close()
print("Loaded into db/saas_analytics.db")