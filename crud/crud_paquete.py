import sqlite3
from datetime import datetime
from persistencia.conexion import obtener_conexion


# =====================================
# VALIDACIONES
# =====================================

def fecha_valida(fecha):
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def existe_paquete(paquete_id):
    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id FROM paquetes WHERE id = ?",
            (paquete_id,)
        )
        return cursor.fetchone() is not None
    finally:
        conexion.close()


# =====================================
# AGREGAR PAQUETE
# =====================================

def agregar_paquete(nombre, fecha, costo, cupos):

    if not nombre.strip():
        print("El nombre no puede estar vacío.")
        return False

    if not fecha_valida(fecha):
        print("Fecha inválida. Formato: YYYY-MM-DD")
        return False

    if costo <= 0:
        print("El costo debe ser mayor a cero.")
        return False

    if cupos <= 0:
        print("Los cupos deben ser mayores a cero.")
        return False

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO paquetes
            (nombre, fecha, costo, cupos)
            VALUES (?, ?, ?, ?)
        """, (nombre, fecha, costo, cupos))

        conexion.commit()

        print("Paquete agregado correctamente.")
        return True

    finally:
        conexion.close()


# =====================================
# LISTAR PAQUETES
# =====================================

def listar_paquetes():

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, nombre, fecha, costo, cupos
            FROM paquetes
            ORDER BY fecha
        """)

        return cursor.fetchall()

    finally:
        conexion.close()


def mostrar_paquetes():

    paquetes = listar_paquetes()

    if not paquetes:
        print("No existen paquetes registrados.")
        return

    print("\n=== PAQUETES ===")

    for paquete in paquetes:
        print("-------------------------")
        print(f"ID: {paquete[0]}")
        print(f"Nombre: {paquete[1]}")
        print(f"Fecha: {paquete[2]}")
        print(f"Costo: ${paquete[3]:,.0f}")
        print(f"Cupos: {paquete[4]}")
        print("-------------------------")


# =====================================
# MODIFICAR PAQUETE
# =====================================

def modificar_paquete(id_paquete, nombre, fecha, costo, cupos):

    if not existe_paquete(id_paquete):
        print("El paquete no existe.")
        return False

    if not nombre.strip():
        print("El nombre no puede estar vacío.")
        return False

    if not fecha_valida(fecha):
        print("Fecha inválida.")
        return False

    if costo <= 0 or cupos < 0:
        print("Costo o cupos inválidos.")
        return False

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE paquetes
            SET nombre = ?,
                fecha = ?,
                costo = ?,
                cupos = ?
            WHERE id = ?
        """, (nombre, fecha, costo, cupos, id_paquete))

        conexion.commit()

        print("Paquete actualizado correctamente.")
        return True

    finally:
        conexion.close()


# =====================================
# ELIMINAR PAQUETE
# =====================================

def eliminar_paquete(id_paquete):

    if not existe_paquete(id_paquete):
        print("El paquete no existe.")
        return False

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute(
            "DELETE FROM paquetes WHERE id = ?",
            (id_paquete,)
        )

        conexion.commit()

        print("Paquete eliminado correctamente.")
        return True

    except sqlite3.IntegrityError:
        print("No se puede eliminar un paquete con registros asociados.")
        return False

    finally:
        conexion.close()


# =====================================
# ASOCIAR DESTINOS A PAQUETES
# =====================================

def agregar_destino_a_paquete(paquete_id, destino_id):

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT id FROM paquetes WHERE id = ?",
            (paquete_id,)
        )

        if cursor.fetchone() is None:
            print("El paquete no existe.")
            return False

        cursor.execute(
            "SELECT id FROM destinos WHERE id = ?",
            (destino_id,)
        )

        if cursor.fetchone() is None:
            print("El destino no existe.")
            return False

        cursor.execute("""
            SELECT 1
            FROM paquete_destino
            WHERE paquete_id = ?
            AND destino_id = ?
        """, (paquete_id, destino_id))

        if cursor.fetchone():
            print("Este destino ya está asociado al paquete.")
            return False

        cursor.execute("""
            INSERT INTO paquete_destino
            (paquete_id, destino_id)
            VALUES (?, ?)
        """, (paquete_id, destino_id))

        conexion.commit()

        print("Destino asociado correctamente al paquete.")
        return True

    finally:
        conexion.close()