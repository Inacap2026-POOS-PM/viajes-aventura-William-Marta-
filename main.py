from persistencia.repositorio_usuario import *
from persistencia.repositorio_destino import *
from persistencia.repositorio_paquete import *
from persistencia.repositorio_reserva import *

from seguridad.autenticacion import *

from crud.crud_destino import *
from crud.crud_paquete import *
from crud.crud_reserva import *

# Crear tablas
crear_tabla_usuario()
crear_tabla_destinos()
crear_tabla_paquetes()
crear_tabla_reservas()

# ==========================
# LOGIN
# ==========================

intentos = 3

while True:

    print("\n=== VIAJES AVENTURA ===")
    print("1. Registrarse")
    print("2. Iniciar sesión")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        nombre = input("Nombre: ")
        correo = input("Correo: ")
        password = input("Contraseña: ")

        try:
            registrar_usuario(nombre, correo, password)
            print("Usuario registrado correctamente.")
        except:
            print("Error: correo ya registrado.")

    elif opcion == "2":

        while intentos > 0:

            correo = input("Correo: ")
            password = input("Contraseña: ")

            if iniciar_sesion(correo, password):

                print("Inicio de sesión exitoso")

                # ==========================
                # MENU PRINCIPAL
                # ==========================

                while True:

                    print("\n=== MENU PRINCIPAL ===")
                    print("1. Gestionar Destinos")
                    print("2. Gestionar Paquetes")
                    print("3. Gestionar Reservas")
                    print("4. Cerrar sesión")

                    menu = input("Seleccione: ")

                    # ==========================
                    # DESTINOS
                    # ==========================

                    if menu == "1":

                        while True:

                            print("\n=== DESTINOS ===")
                            print("1. Agregar")
                            print("2. Listar")
                            print("3. Modificar")
                            print("4. Eliminar")
                            print("5. Volver")

                            op = input("Seleccione: ")

                            if op == "1":

                                nombre = input("Nombre: ")
                                pais = input("País: ")
                                precio = float(input("Precio: "))

                                agregar_destino(
                                    nombre,
                                    pais,
                                    precio
                                )

                                print("Destino agregado.")

                            elif op == "2":

                                destinos = listar_destinos()

                                for d in destinos:
                                    print(d)

                            elif op == "3":

                                id_destino = int(input("ID: "))
                                nombre = input("Nuevo nombre: ")
                                pais = input("Nuevo país: ")
                                precio = float(input("Nuevo precio: "))

                                modificar_destino(
                                    id_destino,
                                    nombre,
                                    pais,
                                    precio
                                )

                                print("Destino actualizado.")

                            elif op == "4":

                                id_destino = int(
                                    input("ID a eliminar: ")
                                )

                                eliminar_destino(
                                    id_destino
                                )

                                print("Destino eliminado.")

                            elif op == "5":
                                break

                    # ==========================
                    # PAQUETES
                    # ==========================

                    elif menu == "2":

                        while True:

                            print("\n=== PAQUETES ===")
                            print("1. Agregar")
                            print("2. Listar")
                            print("3. Modificar")
                            print("4. Eliminar")
                            print("5. Volver")

                            op = input("Seleccione: ")

                            if op == "1":

                                nombre = input("Nombre: ")
                                fecha = input("Fecha: ")
                                costo = float(
                                    input("Costo: ")
                                )

                                agregar_paquete(
                                    nombre,
                                    fecha,
                                    costo
                                )

                                print("Paquete agregado.")

                            elif op == "2":

                                paquetes = listar_paquetes()

                                for p in paquetes:
                                    print(p)

                            elif op == "3":

                                id_paquete = int(
                                    input("ID: ")
                                )

                                nombre = input(
                                    "Nuevo nombre: "
                                )

                                fecha = input(
                                    "Nueva fecha: "
                                )

                                costo = float(
                                    input("Nuevo costo: ")
                                )

                                modificar_paquete(
                                    id_paquete,
                                    nombre,
                                    fecha,
                                    costo
                                )

                                print("Paquete actualizado.")

                            elif op == "4":

                                id_paquete = int(
                                    input("ID: ")
                                )

                                eliminar_paquete(
                                    id_paquete
                                )

                                print("Paquete eliminado.")

                            elif op == "5":
                                break

                    # ==========================
                    # RESERVAS
                    # ==========================

                    elif menu == "3":

                        while True:

                            print("\n=== RESERVAS ===")
                            print("1. Crear reserva")
                            print("2. Ver reservas")
                            print("3. Cancelar reserva")
                            print("4. Volver")

                            op = input("Seleccione: ")

                            if op == "1":

                                usuario_id = int(
                                    input("ID Usuario: ")
                                )

                                paquete_id = int(
                                    input("ID Paquete: ")
                                )

                                crear_reserva(
                                    usuario_id,
                                    paquete_id
                                )

                                print("Reserva creada.")

                            elif op == "2":

                                reservas = listar_reservas()

                                for r in reservas:
                                    print(r)

                            elif op == "3":

                                id_reserva = int(
                                    input(
                                        "ID de reserva: "
                                    )
                                )

                                cancelar_reserva(
                                    id_reserva
                                )

                                print(
                                    "Reserva cancelada."
                                )

                            elif op == "4":
                                break

                    elif menu == "4":
                        break

                break

            else:

                intentos -= 1

                print(
                    f"Credenciales incorrectas. "
                    f"Intentos restantes: {intentos}"
                )

        if intentos == 0:

            print(
                "Acceso denegado. "
                "Máximo de intentos alcanzado."
            )

            break

    elif opcion == "3":

        print("Hasta luego.")
        break

    else:

        print("Opción inválida.")