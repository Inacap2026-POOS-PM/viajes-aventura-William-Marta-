from persistencia.conexion import obtener_conexion
from seguridad.hash_password import *

def registrar_usuario(nombre, correo, password):

    hash_pw = generar_hash(password)

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        """
        INSERT INTO usuarios(nombre,correo,password)
        VALUES(?,?,?)
        """,
        (nombre,correo,hash_pw)
    )

    conexion.commit()
    conexion.close()

def iniciar_sesion(correo,password):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE correo=?",
        (correo,)
    )

    usuario = cursor.fetchone()

    conexion.close()

    if usuario:

        return verificar_password(
            password,
            usuario[3]
        )

    return False