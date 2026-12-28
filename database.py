import mysql.connector

def get_connection():

    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mysql@220919",
        database="speed_calculator"
    )

    return db