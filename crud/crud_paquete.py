from persistencia.conexion import obtener_conexion
from datetime import datetime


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


def fecha_valida(fecha):

    try:

        datetime.strptime(
            fecha,
            "%Y-%m-%d"
        )

        return True

    except ValueError:

        return False


def agregar_paquete(
        nombre,
        fecha,
        costo
):

    if not nombre.strip():

        print(
            "\n❌ El nombre no puede estar vacío."
        )

        return False

    if not fecha_valida(fecha):

        print(
            "\n❌ Fecha inválida."
            "\nFormato correcto: YYYY-MM-DD"
        )

        return False

    if costo <= 0:

        print(
            "\n❌ El costo debe ser mayor a cero."
        )

        return False

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO paquetes
            (nombre, fecha, costo)
            VALUES (?, ?, ?)
        """, (
            nombre,
            fecha,
            costo
        ))

        conexion.commit()

        print(
            "\n✅ Paquete agregado correctamente."
        )

        return True

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )

        return False

    finally:

        conexion.close()


def listar_paquetes():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            nombre,
            fecha,
            costo
        FROM paquetes
        ORDER BY fecha
    """)

    paquetes = cursor.fetchall()

    conexion.close()

    return paquetes


def mostrar_paquetes():

    paquetes = listar_paquetes()

    if not paquetes:

        print(
            "\nNo existen paquetes."
        )

        return

    print("\n=== PAQUETES ===")

    for paquete in paquetes:

        print("---------------------")
        print(f"ID: {paquete[0]}")
        print(f"Nombre: {paquete[1]}")
        print(f"Fecha: {paquete[2]}")
        print(f"Costo: ${paquete[3]}")
        print("---------------------")


def modificar_paquete(
        id_paquete,
        nombre,
        fecha,
        costo
):

    if not existe_paquete(
            id_paquete
    ):

        print(
            "\n❌ El paquete no existe."
        )

        return False

    if costo <= 0:

        print(
            "\n❌ Costo inválido."
        )

        return False

    if not fecha_valida(fecha):

        print(
            "\n❌ Fecha inválida."
        )

        return False

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE paquetes
        SET nombre = ?,
            fecha = ?,
            costo = ?
        WHERE id = ?
    """, (
        nombre,
        fecha,
        costo,
        id_paquete
    ))

    conexion.commit()
    conexion.close()

    print(
        "\n✅ Paquete actualizado."
    )

    return True


def eliminar_paquete(id_paquete):

    if not existe_paquete(
            id_paquete
    ):

        print(
            "\n❌ El paquete no existe."
        )

        return False

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        """
        DELETE FROM paquetes
        WHERE id = ?
        """,
        (id_paquete,)
    )

    conexion.commit()
    conexion.close()

    print(
        "\n✅ Paquete eliminado."
    )

    return True