import pandas as pd
from sqlalchemy import create_engine

USER = 'root'
PASSWORD = 'Myempire!407'
HOST = 'localhost'
PORT = '3306'
DATABASE = 'etl_project1'

engine = create_engine(
    f'mysql+pymysql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}',
    isolation_level="AUTOCOMMIT"
)

def extract():
    try:
        print("Extracting data...")
        df = pd.read_csv("orders.csv")
        return df
    except Exception as e:
        print("Extract ERROR:", e)

def transform(df):
    try:
        print("Transforming data...")
        df = df.drop_duplicates()
        df['order_date'] = pd.to_datetime(df['order_date'], dayfirst=True)
        df['profit'] = df['amount'] * 0.2
        return df
    except Exception as e:
        print("Transform ERROR:", e)

def load(df):
    try:
        print("Loading data...")
        df.to_sql("orders", con=engine, if_exists='replace', index=False, chunksize=1000)
        print("Data loaded successfully!")
    except Exception as e:
        print("Load ERROR:", e)

df = extract()
df = transform(df)
load(df)

print("ETL Completed")