from persistencia.conexion import obtener_conexion


def agregar_destino(nombre, pais, precio):

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO destinos(nombre, pais, precio)
            VALUES (?, ?, ?)
        """, (nombre, pais, precio))

        conexion.commit()
        return True

    except Exception as e:
        print("Error:", e)
        return False

    finally:
        conexion.close()


def listar_destinos():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, pais, precio
        FROM destinos
        ORDER BY nombre
    """)

    datos = cursor.fetchall()

    conexion.close()

    return datos


def modificar_destino(id_destino, nombre, pais, precio):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE destinos
        SET nombre = ?, pais = ?, precio = ?
        WHERE id = ?
    """, (nombre, pais, precio, id_destino))

    conexion.commit()
    conexion.close()


def eliminar_destino(id_destino):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM destinos WHERE id = ?",
        (id_destino,)
    )

    conexion.commit()
    conexion.close()