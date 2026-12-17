
import mysql.connector
from mysql.connector import Error


def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="db_toko_atk",
            port=3306
        )

        if connection.is_connected():
            return connection

    except Error as e:
        print("Koneksi database gagal:", e)

    return None
