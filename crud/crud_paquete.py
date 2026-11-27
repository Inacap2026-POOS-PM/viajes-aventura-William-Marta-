from persistencia.conexion import obtener_conexion


def agregar_paquete(nombre, fecha, costo):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO paquetes(nombre, fecha, costo)
        VALUES (?, ?, ?)
    """, (nombre, fecha, costo))

    conexion.commit()
    conexion.close()


def listar_paquetes():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, fecha, costo
        FROM paquetes
        ORDER BY fecha
    """)

    paquetes = cursor.fetchall()

    conexion.close()

    return paquetes


def modificar_paquete(id_paquete, nombre, fecha, costo):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE paquetes
        SET nombre = ?, fecha = ?, costo = ?
        WHERE id = ?
    """, (nombre, fecha, costo, id_paquete))

    conexion.commit()
    conexion.close()


def eliminar_paquete(id_paquete):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM paquetes WHERE id = ?",
        (id_paquete,)
    )

    conexion.commit()
    conexion.close()