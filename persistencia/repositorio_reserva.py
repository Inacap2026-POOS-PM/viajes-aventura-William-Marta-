from persistencia.conexion import obtener_conexion

def crear_tabla_reservas():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reservas(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER,
            paquete_id INTEGER,
            FOREIGN KEY(usuario_id) REFERENCES usuarios(id),
            FOREIGN KEY(paquete_id) REFERENCES paquetes(id)
        )
    """)

    conexion.commit()
    conexion.close()