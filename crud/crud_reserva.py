from persistencia.conexion import obtener_conexion


def existe_usuario(usuario_id):

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT id FROM usuarios WHERE id = ?",
            (usuario_id,)
        )

        return cursor.fetchone() is not None

    finally:
        conexion.close()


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


def existe_reserva(reserva_id):

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT id FROM reservas WHERE id = ?",
            (reserva_id,)
        )

        return cursor.fetchone() is not None

    finally:
        conexion.close()


def crear_reserva(usuario_id, paquete_id):

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        # Iniciar transaccion
        cursor.execute("BEGIN IMMEDIATE")

        # Verificar usuario
        cursor.execute(
            "SELECT id FROM usuarios WHERE id = ?",
            (usuario_id,)
        )

        if cursor.fetchone() is None:
            print("El usuario no existe.")
            conexion.rollback()
            return False

        # Descontar un cupo solamente si hay disponibilidad
        cursor.execute("""
            UPDATE paquetes
            SET cupos = cupos - 1
            WHERE id = ?
            AND cupos > 0
        """, (paquete_id,))

        if cursor.rowcount == 0:

            print("No quedan cupos o el paquete no existe.")

            conexion.rollback()
            return False

        # Registrar reserva
        cursor.execute("""
            INSERT INTO reservas
            (usuario_id, paquete_id)
            VALUES (?, ?)
        """, (usuario_id, paquete_id))

        conexion.commit()

        print("Reserva creada correctamente.")
        return True

    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()


def listar_reservas():

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT
                r.id,
                u.nombre,
                p.nombre,
                p.fecha,
                p.costo
            FROM reservas r
            INNER JOIN usuarios u
                ON r.usuario_id = u.id
            INNER JOIN paquetes p
                ON r.paquete_id = p.id
            ORDER BY r.id
        """)

        return cursor.fetchall()

    finally:
        conexion.close()


def mostrar_reservas():

    reservas = listar_reservas()

    if not reservas:
        print("No existen reservas registradas.")
        return

    print("\n=== RESERVAS ===")

    for reserva in reservas:

        print("-------------------------")
        print(f"ID Reserva: {reserva[0]}")
        print(f"Cliente: {reserva[1]}")
        print(f"Paquete: {reserva[2]}")
        print(f"Fecha: {reserva[3]}")
        print(f"Costo: ${reserva[4]:,.0f}")
        print("-------------------------")


def cancelar_reserva(reserva_id):

    conexion = obtener_conexion()

    try:
        cursor = conexion.cursor()

        cursor.execute("BEGIN IMMEDIATE")

        cursor.execute("""
            SELECT paquete_id
            FROM reservas
            WHERE id = ?
        """, (reserva_id,))

        reserva = cursor.fetchone()

        if reserva is None:
            print("La reserva no existe.")
            conexion.rollback()
            return False

        paquete_id = reserva[0]

        cursor.execute(
            "DELETE FROM reservas WHERE id = ?",
            (reserva_id,)
        )

        # Devolver el cupo al paquete
        cursor.execute("""
            UPDATE paquetes
            SET cupos = cupos + 1
            WHERE id = ?
        """, (paquete_id,))

        conexion.commit()

        print("Reserva cancelada correctamente.")
        return True

    except Exception:
        conexion.rollback()
        raise

    finally:
        conexion.close()