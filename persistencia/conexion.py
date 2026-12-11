import sqlite3

def obtener_conexion():
    return sqlite3.connect("datos/viajes_aventura.db")