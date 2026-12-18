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
    mycursor = mydb.cursor()
    mycursor.execute("SHOW TABLES")
    tables = mycursor.fetchall()

    print("Tables in 'android_malware':")
    for table in tables:
        print(table[0])

    mydb.close()
    
except mysql.connector.Error as err:
    print(f"Error: {err}")
