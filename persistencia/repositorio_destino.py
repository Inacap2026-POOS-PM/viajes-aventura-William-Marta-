from persistencia.conexion import obtener_conexion

def crear_tabla_destinos():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS destinos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            pais TEXT NOT NULL,
            precio REAL NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()