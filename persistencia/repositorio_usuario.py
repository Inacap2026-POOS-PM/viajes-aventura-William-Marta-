from persistencia.conexion import obtener_conexion


def crear_tabla_usuario():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            correo TEXT UNIQUE NOT NULL,
            password BLOB NOT NULL,
            rol TEXT NOT NULL DEFAULT 'cliente'
                CHECK (rol IN ('cliente', 'administrador'))
        )
    """)

    conexion.commit()
    conexion.close()