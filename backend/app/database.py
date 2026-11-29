import mysql.connector
import os
from dotenv import load_dotenv
from mysql.connector import Error

load_dotenv()


def obtener_conexion():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password=os.getenv("DB_PASSWORD"),
            database="tu_asistente_tendero"
        )

        if conexion.is_connected():
            return conexion

    except Error as error:
        print(f"Error al conectar con MySQL: {error}")

    return None
