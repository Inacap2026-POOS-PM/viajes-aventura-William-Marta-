from persistencia.conexion import obtener_conexion


def existe_usuario(id_usuario):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE id = ?",
        (id_usuario,)
    )

    usuario = cursor.fetchone()

    conexion.close()

    return usuario is not None


def existe_paquete(id_paquete):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM paquetes WHERE id = ?",
        (id_paquete,)
    )

    paquete = cursor.fetchone()

    conexion.close()

    return paquete is not None


def existe_reserva(id_reserva):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM reservas WHERE id = ?",
        (id_reserva,)
    )

    reserva = cursor.fetchone()

    conexion.close()

    return reserva is not None


def crear_reserva(usuario_id, paquete_id):

    if not existe_usuario(usuario_id):

        print(
            "\n❌ El usuario no existe."
        )

        return False

    if not existe_paquete(paquete_id):

        print(
            "\n❌ El paquete no existe."
        )

        return False

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO reservas
        (usuario_id, paquete_id)
        VALUES (?, ?)
    """, (
        usuario_id,
        paquete_id
    ))

    conexion.commit()
    conexion.close()

    print(
        "\n✅ Reserva creada correctamente."
    )

    return True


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


def mostrar_reservas():

    reservas = listar_reservas()

    if not reservas:

        print(
            "\nNo existen reservas registradas."
        )

        return

    print("\n=== RESERVAS ===")

    for reserva in reservas:

        print("-------------------------")
        print(f"ID Reserva: {reserva[0]}")
        print(f"Cliente: {reserva[1]}")
        print(f"Paquete: {reserva[2]}")
        print(f"Fecha: {reserva[3]}")
        print(f"Costo: ${reserva[4]}")
        print("-------------------------")


def cancelar_reserva(id_reserva):

    if not existe_reserva(id_reserva):

        print(
            "\n❌ La reserva no existe."
        )

        return False

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        """
        DELETE FROM reservas
        WHERE id = ?
        """,
        (id_reserva,)
    )

    conexion.commit()
    conexion.close()

    print(
        "\n✅ Reserva cancelada correctamente."
    )

    return True