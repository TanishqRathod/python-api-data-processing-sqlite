import pandas as pd
import sqlite3

df = pd.read_csv("csv/users_data.csv")

conn = sqlite3.connect("Database/users.db")
df.to_sql("users", conn, if_exists="replace", index=False)

print(pd.read_sql("select * from users", conn))

conn.close()