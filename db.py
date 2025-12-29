import mysql.connector as db_connect
import json
from mysql.connector import Error

def get_patients_data():
    with open("config.json", "r") as config_file:
        config_data = config_file.read()

    config = json.loads(config_data)
    db = config["db"]


    try:
        connection = db_connect.connect(host=db["host"], user=db["user"], password=db["password"], database=db["database"])

        if connection.is_connected:
            print("Database Connection Successful!")

        cursor = connection.cursor(dictionary=True)
        sql = f"select * from {db["view"]}"
        cursor.execute(sql)
        results = cursor.fetchall()
        return results

    except Error as e:
        print(f"Error: {e}")

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()