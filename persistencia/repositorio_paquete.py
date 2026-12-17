from persistencia.conexion import obtener_conexion


def crear_tabla_paquetes():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS paquetes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            fecha TEXT NOT NULL,
            costo REAL NOT NULL,
            cupos INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS paquete_destino(
            paquete_id INTEGER NOT NULL,
            destino_id INTEGER NOT NULL,

            PRIMARY KEY (paquete_id, destino_id),

            FOREIGN KEY (paquete_id)
                REFERENCES paquetes(id),

            FOREIGN KEY (destino_id)
                REFERENCES destinos(id)
        )
    """)

    conexion.commit()
    conexion.close()