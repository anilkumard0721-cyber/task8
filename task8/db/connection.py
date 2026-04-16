import mysql.connector


def get_connection():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Anil@2005kumar",   
        database="university_db"
    )

    return conn