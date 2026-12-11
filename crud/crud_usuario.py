from persistencia.conexion import obtener_conexion


def buscar_usuario(correo):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT *
        FROM usuarios
        WHERE correo = ?
    """, (correo,))

    usuario = cursor.fetchone()

    conexion.close()

    return usuario


def listar_usuarios():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, correo
        FROM usuarios
    """)

    usuarios = cursor.fetchall()

    conexion.close()

    return usuarios