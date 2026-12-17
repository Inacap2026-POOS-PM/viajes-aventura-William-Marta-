import sqlite3

from persistencia.conexion import obtener_conexion
from persistencia.repositorio_usuario import crear_tabla_usuario
from persistencia.repositorio_destino import crear_tabla_destinos
from persistencia.repositorio_paquete import crear_tabla_paquetes
from persistencia.repositorio_reserva import crear_tabla_reservas
from seguridad.autenticacion import registrar_usuario, iniciar_sesion
from crud.crud_destino import (
    agregar_destino, mostrar_destinos, modificar_destino, eliminar_destino
)
from crud.crud_paquete import (
    agregar_paquete, mostrar_paquetes, modificar_paquete,
    eliminar_paquete, agregar_destino_a_paquete
)
from crud.crud_reserva import crear_reserva, mostrar_reservas, cancelar_reserva


def pedir_int(mensaje, minimo=1):
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= minimo:
                return valor
            print(f"El número debe ser mayor o igual a {minimo}.")
        except ValueError:
            print("Debe ingresar un número entero válido.")


def pedir_float(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if 0 < valor < float('inf'):
                return valor
            print("El valor debe ser positivo y finito.")
        except ValueError:
            print("Debe ingresar un número válido.")


def confirmar(mensaje):
    return input(mensaje + " (S/N): ").strip().upper() == "S"


def menu_destinos():
    while True:
        print("\n=== DESTINOS ===\n1. Agregar\n2. Listar\n3. Modificar\n4. Eliminar\n5. Volver")
        op = input("Seleccione: ").strip()
        if op == "1":
            agregar_destino(input("Nombre: ").strip(), input("País: ").strip(), pedir_float("Precio: "))
        elif op == "2":
            mostrar_destinos()
        elif op == "3":
            identificador = pedir_int("ID: ")
            modificar_destino(identificador, input("Nuevo nombre: ").strip(), input("Nuevo país: ").strip(), pedir_float("Nuevo precio: "))
        elif op == "4":
            identificador = pedir_int("ID a eliminar: ")
            if confirmar("¿Eliminar destino?"):
                eliminar_destino(identificador)
            else:
                print("Operación cancelada.")
        elif op == "5":
            return
        else:
            print("Opción inválida.")


def menu_paquetes():
    while True:
        print("\n=== PAQUETES ===\n1. Agregar\n2. Listar\n3. Modificar\n4. Eliminar\n5. Agregar destino a un paquete\n6. Volver")
        op = input("Seleccione: ").strip()
        if op == "1":
            nombre = input("Nombre: ").strip()
            fecha = input("Fecha (YYYY-MM-DD): ").strip()
            costo = pedir_float("Costo: ")
            cupos = pedir_int("Cupos: ")
            agregar_paquete(nombre, fecha, costo, cupos)
        elif op == "2":
            mostrar_paquetes()
        elif op == "3":
            identificador = pedir_int("ID: ")
            nombre = input("Nuevo nombre: ").strip()
            fecha = input("Nueva fecha (YYYY-MM-DD): ").strip()
            costo = pedir_float("Nuevo costo: ")
            cupos = pedir_int("Nuevos cupos: ")
            modificar_paquete(identificador, nombre, fecha, costo, cupos)
        elif op == "4":
            identificador = pedir_int("ID a eliminar: ")
            if confirmar("¿Eliminar paquete?"):
                eliminar_paquete(identificador)
            else:
                print("Operación cancelada.")
        elif op == "5":
            print("\n=== ASOCIAR DESTINO A PAQUETE ===")
            mostrar_paquetes()
            mostrar_destinos()
            paquete_id = pedir_int("ID del paquete: ")
            destino_id = pedir_int("ID del destino: ")
            try:
                agregar_destino_a_paquete(paquete_id, destino_id)
            except sqlite3.IntegrityError:
                print("No se pudo asociar: relación duplicada o identificador inválido.")
        elif op == "6":
            return
        else:
            print("Opción inválida.")


def listar_mis_reservas(usuario_id):
    with obtener_conexion() as conexion:
        filas = conexion.execute("""
            SELECT r.id, p.nombre, p.fecha, p.costo
            FROM reservas r JOIN paquetes p ON p.id = r.paquete_id
            WHERE r.usuario_id = ? ORDER BY r.id
        """, (usuario_id,)).fetchall()
    if not filas:
        print("No tienes reservas registradas.")
    for id_reserva, nombre, fecha, costo in filas:
        print(f"Reserva: {id_reserva} | Paquete: {nombre} | Fecha: {fecha} | Costo: ${costo:,.0f}")


def cancelar_mi_reserva(usuario_id, reserva_id):
    """Cancela únicamente una reserva propia y devuelve un cupo en una transacción."""
    conexion = obtener_conexion()
    try:
        conexion.execute("BEGIN IMMEDIATE")
        fila = conexion.execute(
            "SELECT paquete_id FROM reservas WHERE id = ? AND usuario_id = ?",
            (reserva_id, usuario_id)
        ).fetchone()
        if fila is None:
            conexion.rollback()
            print("La reserva no existe o no te pertenece.")
            return False
        conexion.execute(
            "DELETE FROM reservas WHERE id = ? AND usuario_id = ?",
            (reserva_id, usuario_id)
        )
        conexion.execute(
            "UPDATE paquetes SET cupos = cupos + 1 WHERE id = ?", (fila[0],)
        )
        conexion.commit()
        print("Reserva cancelada correctamente.")
        return True
    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error al cancelar la reserva: {error}")
        return False
    finally:
        conexion.close()


def menu_reservas_cliente(usuario_id):
    while True:
        print("\n=== MIS RESERVAS ===\n1. Crear reserva\n2. Consultar mis reservas\n3. Cancelar reserva\n4. Volver")
        op = input("Seleccione: ").strip()
        if op == "1":
            mostrar_paquetes()
            resultado = crear_reserva(usuario_id, pedir_int("ID del paquete: "))
            if not resultado:
                print("No quedan cupos o el paquete no existe.")
        elif op == "2":
            listar_mis_reservas(usuario_id)
        elif op == "3":
            reserva_id = pedir_int("ID de reserva: ")
            if confirmar("¿Cancelar reserva?"):
                cancelar_mi_reserva(usuario_id, reserva_id)
            else:
                print("Operación cancelada.")
        elif op == "4":
            return
        else:
            print("Opción inválida.")


def menu_reservas_admin(usuario_id):
    while True:
        print("\n=== RESERVAS ===\n1. Crear reserva\n2. Ver reservas\n3. Cancelar reserva\n4. Volver")
        op = input("Seleccione: ").strip()
        if op == "1":
            mostrar_paquetes()
            paquete_id = pedir_int("ID Paquete: ")
            resultado = crear_reserva(usuario_id, paquete_id)
            if not resultado:
                print("No quedan cupos o el paquete no existe.")
        elif op == "2":
            mostrar_reservas()
        elif op == "3":
            reserva_id = pedir_int("ID Reserva: ")
            if confirmar("¿Cancelar reserva?"):
                cancelar_reserva(reserva_id)
            else:
                print("Operación cancelada.")
        elif op == "4":
            return
        else:
            print("Opción inválida.")


def menu_principal(usuario):
    usuario_id, nombre, _, _, rol = usuario
    print(f"\nBienvenido: {nombre} | Rol: {rol}")
    while True:
        if rol == "administrador":
            print("\n=== MENÚ ADMINISTRADOR ===\n1. Gestionar Destinos\n2. Gestionar Paquetes\n3. Gestionar Reservas\n4. Cerrar sesión")
            opcion = input("Seleccione: ").strip()
            if opcion == "1":
                menu_destinos()
            elif opcion == "2":
                menu_paquetes()
            elif opcion == "3":
                menu_reservas_admin(usuario_id)
            elif opcion == "4":
                print("Sesión cerrada.")
                return
            else:
                print("Opción inválida.")
        elif rol == "cliente":
            print("\n=== MENÚ CLIENTE ===\n1. Consultar Paquetes\n2. Gestionar Mis Reservas\n3. Cerrar sesión")
            opcion = input("Seleccione: ").strip()
            if opcion == "1":
                mostrar_paquetes()
            elif opcion == "2":
                menu_reservas_cliente(usuario_id)
            elif opcion == "3":
                print("Sesión cerrada.")
                return
            else:
                print("Opción inválida.")
        else:
            print("Rol no autorizado. Sesión cerrada.")
            return


def main():
    crear_tabla_usuario()
    crear_tabla_destinos()
    crear_tabla_paquetes()
    crear_tabla_reservas()
    while True:
        print("\n=== VIAJES AVENTURA ===\n1. Registrarse\n2. Iniciar sesión\n3. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            for intento in range(3):
                nombre = input("Nombre: ").strip()
                correo = input("Correo: ").strip()
                password = input("Contraseña: ")
                try:
                    registrar_usuario(nombre, correo, password)
                    print("Usuario registrado correctamente.")
                    break
                except (ValueError, sqlite3.IntegrityError) as error:
                    print(f"Registro rechazado: {error}. Intentos restantes: {2 - intento}")
            else:
                print("Registro bloqueado. Reinicie el programa.")
                return
        elif opcion == "2":
            for intento in range(3):
                correo = input("Correo: ").strip()
                password = input("Contraseña: ")
                usuario = iniciar_sesion(correo, password)
                if usuario:
                    if len(usuario) < 5:
                        print("Error: autenticacion.py debe devolver (id, nombre, correo, password, rol).")
                        return
                    print("Inicio de sesión exitoso.")
                    menu_principal(usuario)
                    break
                print(f"Credenciales incorrectas. Intentos restantes: {2 - intento}")
            else:
                print("Acceso bloqueado. Reinicie el programa.")
                return
        elif opcion == "3":
            print("Gracias por usar Viajes Aventura.")
            return
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
