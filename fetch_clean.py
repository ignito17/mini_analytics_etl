import requests
import pandas as pd
import sqlite3
from datetime import datetime

# Config

API_URL="https://jsonplaceholder.typicode.com/posts"
DB_NAME="data.db"
TABLE_NAME="posts"

# FETCH DATA

print("Fetching data from API...")
response = requests.get(API_URL)
response.raise_for_status()
data = response.json()

# CLEAN DATA

print("Cleaning data..")
df = pd.DataFrame(data)

# Add ingestion timestamp
df["ingested_at"]=datetime.utcnow().isoformat()

# Exmaple cleaning
# - rename columns
# - ensure correct types

df.rename(columns={"userId":"user_id"},inplace=True)
df["id"] = df["id"].astype(int)
df["user_id"] = df["user_id"].astype(int)


# Store in Sqlite

print("Storing data into SQLite..")
conn = sqlite3.connect(DB_NAME)
df.to_sql(TABLE_NAME, conn, if_exists="replace",index=False)
conn.close()

print("Pipeline completed successfully")

