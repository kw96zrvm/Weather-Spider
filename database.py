import sqlite3
import pandas as pd
from config import DB_NAME


def save_to_db(df):
    conn = sqlite3.connect(DB_NAME)
    df.to_sql("weather", conn, if_exists="replace", index=False)
    conn.close()
    print(f"数据已存入 {DB_NAME}")


def query_from_db():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql("SELECT * FROM weather", conn)
    conn.close()
    return df


def query_by_city(city_name):
    conn = sqlite3.connect(DB_NAME)
    query = "SELECT * FROM weather WHERE city = ?"
    df = pd.read_sql(query, conn, params=(city_name,))
    conn.close()
    return df


def query_hot():
    df = query_from_db()
    return df.loc[df["temperature"].idxmax()]