from persistencia.conexion import obtener_conexion

def crear_tabla_paquetes():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS paquetes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            fecha TEXT NOT NULL,
            costo REAL NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()