import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

try:
    mydb = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        charset="utf8",
        database=os.getenv("DB_NAME")
   
    )
    print("Connection successful")
    mydb.close()
except mysql.connector.Error as err:
    print(f"Error: {err}")
