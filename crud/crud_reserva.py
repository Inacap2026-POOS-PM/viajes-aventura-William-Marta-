from persistencia.conexion import obtener_conexion


def crear_reserva(usuario_id, paquete_id):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO reservas(usuario_id, paquete_id)
        VALUES (?, ?)
    """, (usuario_id, paquete_id))

    conexion.commit()
    conexion.close()


def listar_reservas():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            reservas.id,
            usuarios.nombre,
            paquetes.nombre,
            paquetes.fecha,
            paquetes.costo
        FROM reservas
        INNER JOIN usuarios
            ON reservas.usuario_id = usuarios.id
        INNER JOIN paquetes
            ON reservas.paquete_id = paquetes.id
    """)

    reservas = cursor.fetchall()

    conexion.close()

    return reservas


def cancelar_reserva(id_reserva):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM reservas WHERE id = ?",
        (id_reserva,)
    )

    conexion.commit()
    conexion.close()