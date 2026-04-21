import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="ASIBD#12",
        database="mini_erp"
    )
