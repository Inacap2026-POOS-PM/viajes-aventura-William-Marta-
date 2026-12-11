from persistencia.conexion import obtener_conexion


def existe_destino(id_destino):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM destinos WHERE id = ?",
        (id_destino,)
    )

    destino = cursor.fetchone()

    conexion.close()

    return destino is not None


def agregar_destino(nombre, pais, precio):

    if not nombre.strip():

        print(
            "El nombre no puede estar vacío."
        )

        return False

    if not pais.strip():

        print(
            "El país no puede estar vacío."
        )

        return False

    if precio <= 0:

        print(
            "El precio debe ser mayor a cero."
        )

        return False

    try:

        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO destinos
            (nombre, pais, precio)
            VALUES (?, ?, ?)
        """, (nombre, pais, precio))

        conexion.commit()

        print(
            "\n✅ Destino agregado correctamente."
        )

        return True

    except Exception as e:

        print(
            f"\n❌ Error: {e}"
        )

        return False

    finally:

        conexion.close()


def listar_destinos():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            nombre,
            pais,
            precio
        FROM destinos
        ORDER BY nombre
    """)

    datos = cursor.fetchall()

    conexion.close()

    return datos


def mostrar_destinos():

    destinos = listar_destinos()

    if not destinos:

        print(
            "\nNo existen destinos registrados."
        )

        return

    print("\n=== DESTINOS ===")

    for destino in destinos:

        print("---------------------")
        print(f"ID: {destino[0]}")
        print(f"Nombre: {destino[1]}")
        print(f"País: {destino[2]}")
        print(f"Precio: ${destino[3]}")
        print("---------------------")


def modificar_destino(
        id_destino,
        nombre,
        pais,
        precio
):

    if not existe_destino(
            id_destino
    ):

        print(
            "\n❌ El destino no existe."
        )

        return False

    if precio <= 0:

        print(
            "\n❌ Precio inválido."
        )

        return False

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE destinos
        SET nombre = ?,
            pais = ?,
            precio = ?
        WHERE id = ?
    """, (
        nombre,
        pais,
        precio,
        id_destino
    ))

    conexion.commit()
    conexion.close()

    print(
        "\n✅ Destino actualizado."
    )

    return True


def eliminar_destino(id_destino):

    if not existe_destino(
            id_destino
    ):

        print(
            "\n❌ El destino no existe."
        )

        return False

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        """
        DELETE FROM destinos
        WHERE id = ?
        """,
        (id_destino,)
    )

    conexion.commit()
    conexion.close()

    print(
        "\n✅ Destino eliminado."
    )

    return True