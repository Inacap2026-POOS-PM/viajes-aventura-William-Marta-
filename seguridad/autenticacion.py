import re
import sqlite3

from persistencia.conexion import obtener_conexion
from seguridad.hash_password import generar_hash, verificar_password


def correo_valido(correo):

    patron = r"^[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}$"

    return bool(re.fullmatch(patron, correo))


def usuario_existe(correo):

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT id FROM usuarios WHERE correo = ?",
            (correo,)
        )

        return cursor.fetchone() is not None

    finally:
        conexion.close()


def registrar_usuario(nombre, correo, password):

    nombre = nombre.strip()
    correo = correo.strip().lower()

    if not nombre:
        raise ValueError("El nombre no puede estar vacío.")

    if not correo_valido(correo):
        raise ValueError("Correo electrónico inválido.")

    if len(password) < 4:
        raise ValueError(
            "La contraseña debe tener al menos 4 caracteres."
        )

    if usuario_existe(correo):
        raise ValueError("El correo ya está registrado.")

    hash_pw = generar_hash(password)

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO usuarios
            (nombre, correo, password, rol)
            VALUES (?, ?, ?, ?)
        """, (
            nombre,
            correo,
            hash_pw,
            "cliente"
        ))

        conexion.commit()

        return True

    except sqlite3.IntegrityError:
        raise ValueError("El correo ya está registrado.")

    finally:
        conexion.close()


def iniciar_sesion(correo, password):

    correo = correo.strip().lower()

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, correo, password, rol
            FROM usuarios
            WHERE correo = ?
        """, (correo,))

        usuario = cursor.fetchone()

    finally:
        conexion.close()

    if usuario and verificar_password(password, usuario[3]):
        return usuario

    return None