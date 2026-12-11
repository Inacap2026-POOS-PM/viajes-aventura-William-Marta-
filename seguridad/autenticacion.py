from persistencia.conexion import obtener_conexion
from seguridad.hash_password import *


def correo_valido(correo):

    if "@" not in correo:
        return False

    if "." not in correo:
        return False

    return True


def usuario_existe(correo):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE correo = ?",
        (correo,)
    )

    usuario = cursor.fetchone()

    conexion.close()

    return usuario is not None


def registrar_usuario(nombre, correo, password):

    if not correo_valido(correo):
        raise ValueError(
            "Correo inválido."
        )

    if len(password) < 4:
        raise ValueError(
            "La contraseña debe tener al menos 4 caracteres."
        )

    if usuario_existe(correo):
        raise ValueError(
            "El correo ya está registrado."
        )

    hash_pw = generar_hash(password)

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        """
        INSERT INTO usuarios
        (nombre, correo, password)
        VALUES (?, ?, ?)
        """,
        (nombre, correo, hash_pw)
    )

    conexion.commit()
    conexion.close()

    return True


def iniciar_sesion(correo, password):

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