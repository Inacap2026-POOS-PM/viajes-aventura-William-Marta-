from persistencia.repositorio_usuario import *
from persistencia.repositorio_destino import *
from persistencia.repositorio_paquete import *
from persistencia.repositorio_reserva import *

from seguridad.autenticacion import *

from crud.crud_destino import *
from crud.crud_paquete import *
from crud.crud_reserva import *

# ==========================
# CREAR TABLAS
# ==========================

crear_tabla_usuario()
crear_tabla_destinos()
crear_tabla_paquetes()
crear_tabla_reservas()


# ==========================
# FUNCIONES AUXILIARES
# ==========================

def pedir_int(mensaje):

    while True:

        try:
            return int(input(mensaje))

        except ValueError:
            print("❌ Debe ingresar un número entero.")


def pedir_float(mensaje):

    while True:

        try:

            valor = float(input(mensaje))

            if valor <= 0:

                print(
                    "❌ El valor debe ser mayor que 0."
                )

                continue

            return valor

        except ValueError:

            print(
                "❌ Debe ingresar un número válido."
            )


# ==========================
# SISTEMA
# ==========================

while True:

    print("\n==========================")
    print("     VIAJES AVENTURA")
    print("==========================")
    print("1. Registrarse")
    print("2. Iniciar sesión")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    # ==========================
    # REGISTRO
    # ==========================

    if opcion == "1":

        intentos_registro = 3

        while intentos_registro > 0:

            nombre = input("Nombre: ").strip()

            correo = input("Correo: ").strip()

            password = input(
                "Contraseña: "
            ).strip()

            try:

                registrar_usuario(
                    nombre,
                    correo,
                    password
                )

                print(
                    "\n✅ Usuario registrado correctamente."
                )

                break

            except Exception as e:

                print(
                    f"\n❌ {e}"
                )

                intentos_registro -= 1

                print(
                    f"Intentos restantes: "
                    f"{intentos_registro}"
                )

        if intentos_registro == 0:

            print(
                "\n🔒 Registro bloqueado."
            )

            exit()

    # ==========================
    # LOGIN
    # ==========================

    elif opcion == "2":

        intentos = 3

        acceso = False

        while intentos > 0:

            correo = input(
                "Correo: "
            ).strip()

            password = input(
                "Contraseña: "
            ).strip()

            if iniciar_sesion(
                correo,
                password
            ):

                acceso = True

                print(
                    "\n✅ Inicio de sesión exitoso."
                )

                break

            intentos -= 1

            print(
                f"\n❌ Credenciales incorrectas."
                f"\nIntentos restantes: {intentos}"
            )

        if not acceso:

            print(
                "\n🔒 Acceso bloqueado."
                "\nReinicie el sistema."
            )

            exit()

        # ==========================
        # MENÚ PRINCIPAL
        # ==========================

        while True:

            print("\n==========================")
            print("      MENÚ PRINCIPAL")
            print("==========================")
            print("1. Gestionar Destinos")
            print("2. Gestionar Paquetes")
            print("3. Gestionar Reservas")
            print("4. Cerrar sesión")

            menu = input(
                "Seleccione: "
            )

            # ==========================
            # DESTINOS
            # ==========================

            if menu == "1":

                while True:

                    print(
                        "\n=== DESTINOS ==="
                    )

                    print("1. Agregar")
                    print("2. Listar")
                    print("3. Modificar")
                    print("4. Eliminar")
                    print("5. Volver")

                    op = input(
                        "Seleccione: "
                    )

                    if op == "1":

                        nombre = input(
                            "Nombre: "
                        )

                        pais = input(
                            "País: "
                        )

                        precio = pedir_float(
                            "Precio: "
                        )

                        agregar_destino(
                            nombre,
                            pais,
                            precio
                        )

                    elif op == "2":

                        mostrar_destinos()

                    elif op == "3":

                        id_destino = pedir_int(
                            "ID: "
                        )

                        nombre = input(
                            "Nuevo nombre: "
                        )

                        pais = input(
                            "Nuevo país: "
                        )

                        precio = pedir_float(
                            "Nuevo precio: "
                        )

                        modificar_destino(
                            id_destino,
                            nombre,
                            pais,
                            precio
                        )

                    elif op == "4":

                        id_destino = pedir_int(
                            "ID a eliminar: "
                        )

                        confirmar = input(
                            "¿Eliminar destino? (S/N): "
                        )

                        if confirmar.upper() == "S":

                            eliminar_destino(
                                id_destino
                            )

                        else:

                            print(
                                "Operación cancelada."
                            )

                    elif op == "5":

                        break

                    else:

                        print(
                            "Opción inválida."
                        )

            # ==========================
            # PAQUETES
            # ==========================

            elif menu == "2":

                while True:

                    print(
                        "\n=== PAQUETES ==="
                    )

                    print("1. Agregar")
                    print("2. Listar")
                    print("3. Modificar")
                    print("4. Eliminar")
                    print("5. Volver")

                    op = input(
                        "Seleccione: "
                    )

                    if op == "1":

                        nombre = input(
                            "Nombre: "
                        )

                        fecha = input(
                            "Fecha (YYYY-MM-DD): "
                        )

                        costo = pedir_float(
                            "Costo: "
                        )

                        agregar_paquete(
                            nombre,
                            fecha,
                            costo
                        )

                    elif op == "2":

                        mostrar_paquetes()

                    elif op == "3":

                        id_paquete = pedir_int(
                            "ID: "
                        )

                        nombre = input(
                            "Nuevo nombre: "
                        )

                        fecha = input(
                            "Nueva fecha: "
                        )

                        costo = pedir_float(
                            "Nuevo costo: "
                        )

                        modificar_paquete(
                            id_paquete,
                            nombre,
                            fecha,
                            costo
                        )

                    elif op == "4":

                        id_paquete = pedir_int(
                            "ID a eliminar: "
                        )

                        confirmar = input(
                            "¿Eliminar paquete? (S/N): "
                        )

                        if confirmar.upper() == "S":

                            eliminar_paquete(
                                id_paquete
                            )

                        else:

                            print(
                                "Operación cancelada."
                            )

                    elif op == "5":

                        break

                    else:

                        print(
                            "Opción inválida."
                        )

            # ==========================
            # RESERVAS
            # ==========================

            elif menu == "3":

                while True:

                    print(
                        "\n=== RESERVAS ==="
                    )

                    print("1. Crear reserva")
                    print("2. Ver reservas")
                    print("3. Cancelar reserva")
                    print("4. Volver")

                    op = input(
                        "Seleccione: "
                    )

                    if op == "1":

                        usuario_id = pedir_int(
                            "ID Usuario: "
                        )

                        paquete_id = pedir_int(
                            "ID Paquete: "
                        )

                        crear_reserva(
                            usuario_id,
                            paquete_id
                        )

                    elif op == "2":

                        mostrar_reservas()

                    elif op == "3":

                        id_reserva = pedir_int(
                            "ID Reserva: "
                        )

                        confirmar = input(
                            "¿Cancelar reserva? (S/N): "
                        )

                        if confirmar.upper() == "S":

                            cancelar_reserva(
                                id_reserva
                            )

                        else:

                            print(
                                "Operación cancelada."
                            )

                    elif op == "4":

                        break

                    else:

                        print(
                            "Opción inválida."
                        )

            elif menu == "4":

                print(
                    "\nSesión cerrada."
                )

                break

            else:

                print(
                    "Opción inválida."
                )

    elif opcion == "3":

        print(
            "\nGracias por usar Viajes Aventura."
        )

        break

    else:

        print(
            "\n❌ Opción inválida."
        )