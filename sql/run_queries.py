import sqlite3
import pandas as pd
import os

conn = sqlite3.connect("db/saas_analytics.db")

for filename in sorted(os.listdir("sql")):
    if filename.endswith(".sql"):
        print(f"\n{'='*60}\n{filename}\n{'='*60}")
        with open(f"sql/{filename}") as f:
            query = f.read()
        print(pd.read_sql_query(query, conn).to_string(index=False))

conn.close()