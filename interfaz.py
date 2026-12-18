"""Interfaz grafica de Viajes Aventura. Ejecutar desde la raiz del proyecto."""
import sqlite3
import json
import sys
from pathlib import Path
import bcrypt
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from persistencia.conexion import obtener_conexion
from persistencia.repositorio_usuario import crear_tabla_usuario
from persistencia.repositorio_destino import crear_tabla_destinos
from persistencia.repositorio_paquete import crear_tabla_paquetes
from persistencia.repositorio_reserva import crear_tabla_reservas
from seguridad.autenticacion import registrar_usuario, iniciar_sesion
from crud.crud_destino import agregar_destino, listar_destinos, modificar_destino, eliminar_destino
from crud.crud_paquete import (agregar_paquete, listar_paquetes, modificar_paquete,
                              eliminar_paquete, agregar_destino_a_paquete)
from crud.crud_reserva import crear_reserva


def pedir_texto(parent, titulo, etiqueta):
    value = simpledialog.askstring(titulo, etiqueta, parent=parent)
    if value is None:
        return None
    value = value.strip()
    if not value:
        messagebox.showwarning('Dato invalido', 'El campo no puede estar vacio.', parent=parent)
        return None
    return value


def pedir_numero(parent, titulo, etiqueta, entero=False, cero=False):
    value = simpledialog.askstring(titulo, etiqueta, parent=parent)
    if value is None:
        return None
    try:
        number = int(value) if entero else float(value)
        if number < 0 or (number == 0 and not cero) or (not entero and number == float('inf')):
            raise ValueError
        return number
    except ValueError:
        messagebox.showwarning('Dato invalido', 'Ingrese un numero valido y no negativo.' if cero else 'Ingrese un numero mayor a cero.', parent=parent)
        return None



def ruta_config_admin():
    """Usa la carpeta del proyecto o la carpeta del ejecutable."""
    base = Path(sys.executable).resolve().parent if getattr(sys, 'frozen', False) else Path(__file__).resolve().parent
    return base / 'datos' / 'admin_config.json'


def cargar_hash_admin():
    """Devuelve el hash configurado localmente o lanza un error claro."""
    ruta = ruta_config_admin()
    try:
        with ruta.open('r', encoding='utf-8') as archivo:
            valor = json.load(archivo)['admin_hash']
        if not isinstance(valor, str):
            raise ValueError('Tipo incorrecto')
        resultado = valor.encode('ascii')
        if len(resultado) != 60 or not resultado.startswith((b'$2a$', b'$2b$', b'$2y$')):
            raise ValueError('Formato incorrecto')
        return resultado
    except (OSError, ValueError, KeyError, TypeError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(
            'No se encontro una configuracion administrativa valida.\n'
            'Ejecute primero: python configurar_admin.py\n'
            'y luego vuelva a abrir Viajes Aventura.'
        ) from exc


def autorizacion_admin(parent):
    """Solicita el codigo solo durante el registro de administradores."""
    try:
        hash_bytes = cargar_hash_admin()
    except ValueError as exc:
        messagebox.showwarning('Configuracion administrativa', str(exc), parent=parent)
        return False
    codigo = simpledialog.askstring('Registro administrativo',
                                    'Codigo de acceso administrativo:', show='*', parent=parent)
    if codigo is None:
        return False
    try:
        correcto = bcrypt.checkpw(codigo.encode('utf-8'), hash_bytes)
    except (ValueError, TypeError):
        correcto = False
    if not correcto:
        messagebox.showwarning('Registro administrativo', 'Codigo de acceso incorrecto.', parent=parent)
    return correcto


class ViajesApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Viajes Aventura')
        self.geometry('860x580')
        self.minsize(660, 440)
        self.configure(bg='#f3f7fb')
        self.usuario = None
        self.fallos = 0
        self.registros_fallidos = 0
        self.fallos_admin = 0
        self._configurar_estilo()
        try:
            cargar_hash_admin()
        except ValueError as exc:
            messagebox.showerror('Configuracion inicial requerida', str(exc), parent=self)
            self.destroy()
            return
        try:
            crear_tabla_usuario()
            crear_tabla_destinos()
            crear_tabla_paquetes()
            crear_tabla_reservas()
        except sqlite3.Error as exc:
            messagebox.showerror('Base de datos', str(exc), parent=self)
            self.destroy()
            return
        self.pantalla_acceso()

    def _configurar_estilo(self):
        st = ttk.Style(self)
        if 'clam' in st.theme_names():
            st.theme_use('clam')
        st.configure('TButton', padding=9)
        st.configure('Treeview', rowheight=28)
        st.configure('Treeview.Heading', font=('Segoe UI', 10, 'bold'))
        st.configure('Title.TLabel', font=('Segoe UI', 20, 'bold'), foreground='#173d65')
        st.configure('TLabel', font=('Segoe UI', 10))

    def limpiar(self):
        for child in self.winfo_children():
            child.destroy()

    def pantalla_acceso(self):
        self.limpiar()
        frame = ttk.Frame(self, padding=35)
        frame.pack(expand=True)
        ttk.Label(frame, text='VIAJES AVENTURA', style='Title.TLabel').grid(row=0, column=0, columnspan=2, pady=(0, 25))
        ttk.Label(frame, text='Correo').grid(row=1, column=0, sticky='w', pady=8)
        self.correo = ttk.Entry(frame, width=36)
        self.correo.grid(row=1, column=1, pady=8)
        ttk.Label(frame, text='Contrasena').grid(row=2, column=0, sticky='w', pady=8)
        self.password = ttk.Entry(frame, width=36, show='*')
        self.password.grid(row=2, column=1, pady=8)
        ttk.Label(frame, text='Entrar como').grid(row=3, column=0, sticky='w', pady=8)
        self.rol_acceso = tk.StringVar(value='cliente')
        ttk.Combobox(frame, textvariable=self.rol_acceso, values=('cliente', 'administrador'),
                     state='readonly', width=33).grid(row=3, column=1, pady=8)
        ttk.Button(frame, text='Iniciar sesion', command=self.login).grid(row=4, column=0, columnspan=2, sticky='ew', pady=(20, 8))
        ttk.Button(frame, text='Registrarse', command=self.registrar).grid(row=5, column=0, columnspan=2, sticky='ew', pady=8)
        ttk.Button(frame, text='Salir', command=self.destroy).grid(row=6, column=0, columnspan=2, sticky='ew', pady=8)
        self.correo.focus_set()

    def login(self):
        rol_elegido = self.rol_acceso.get()
        try:
            usuario = iniciar_sesion(self.correo.get().strip(), self.password.get())
        except Exception as exc:
            messagebox.showerror('Error de autenticacion', str(exc), parent=self)
            return
        if not usuario or len(usuario) < 5 or usuario[4] != rol_elegido:
            self.fallos += 1
            if self.fallos >= 3:
                messagebox.showerror('Acceso bloqueado', 'Tres intentos fallidos. Reinicie la aplicacion.', parent=self)
                self.destroy()
            else:
                messagebox.showwarning('Acceso denegado', f'Credenciales o rol incorrectos. Restantes: {3-self.fallos}', parent=self)
            return
        self.usuario = usuario
        self.fallos = 0
        self.panel()

    def registrar(self):
        rol = simpledialog.askstring('Tipo de cuenta',
                                    'Tipo de cuenta: cliente o administrador', parent=self)
        if rol is None:
            return
        rol = rol.strip().lower()
        if rol not in ('cliente', 'administrador'):
            messagebox.showwarning('Tipo de cuenta', 'Escriba cliente o administrador.', parent=self)
            return
        # Nunca permitir que el formulario asigne el rol sin autorizacion.
        if rol == 'administrador' and not autorizacion_admin(self):
            self.registros_fallidos += 1
            if self.registros_fallidos >= 3:
                messagebox.showerror('Registro bloqueado', 'Tres intentos fallidos. Reinicie la aplicacion.', parent=self)
                self.destroy()
            else:
                messagebox.showwarning('Registro denegado', f'Autorizacion requerida. Restantes: {3-self.registros_fallidos}', parent=self)
            return
        nombre = pedir_texto(self, 'Registro', 'Nombre completo:')
        if nombre is None:
            return
        correo = pedir_texto(self, 'Registro', 'Correo electronico:')
        if correo is None:
            return
        clave = simpledialog.askstring('Registro', 'Contrasena de la cuenta:', show='*', parent=self)
        if clave is None:
            return
        try:
            # La funcion existente registra siempre como cliente, por seguridad.
            registrar_usuario(nombre, correo, clave)
            if rol == 'administrador':
                # Cambio autorizado en una transaccion. No se permite elegir rol por SQL desde la UI.
                with obtener_conexion() as conn:
                    conn.execute('UPDATE usuarios SET rol=? WHERE correo=? AND rol=?',
                                 ('administrador', correo.strip().lower(), 'cliente'))
            messagebox.showinfo('Registro', f'Cuenta {rol} registrada.', parent=self)
        except (ValueError, sqlite3.Error) as exc:
            self.registros_fallidos += 1
            if self.registros_fallidos >= 3:
                messagebox.showerror('Registro bloqueado', 'Tres intentos fallidos. Reinicie la aplicacion.', parent=self)
                self.destroy()
            else:
                messagebox.showwarning('Registro', f'{exc}\nRestantes: {3-self.registros_fallidos}', parent=self)

    def panel(self):
        self.limpiar()
        barra = ttk.Frame(self, padding=12)
        barra.pack(fill='x')
        ttk.Label(barra, text=f'{self.usuario[1]}  |  {self.usuario[4]}', style='Title.TLabel').pack(side='left')
        ttk.Button(barra, text='Cerrar sesion', command=self.cerrar_sesion).pack(side='right')
        tabs = ttk.Notebook(self)
        tabs.pack(fill='both', expand=True, padx=12, pady=8)
        if self.usuario[4] == 'administrador':
            self.tabla_tab(tabs, 'Destinos', ('ID', 'Nombre', 'Pais', 'Precio'), self.cargar_destinos, 'destinos')
            self.tabla_tab(tabs, 'Paquetes', ('ID', 'Nombre', 'Fecha', 'Costo', 'Cupos'), self.cargar_paquetes, 'paquetes')
            self.tabla_tab(tabs, 'Reservas', ('ID', 'Cliente', 'Paquete', 'Fecha', 'Costo'), self.cargar_reservas, 'reservas_admin')
        else:
            self.tabla_tab(tabs, 'Paquetes disponibles', ('ID', 'Nombre', 'Fecha', 'Costo', 'Cupos'), self.cargar_paquetes, 'consulta')
            self.tabla_tab(tabs, 'Mis reservas', ('ID', 'Paquete', 'Fecha', 'Costo'), self.cargar_mis_reservas, 'reservas_cliente')

    def cerrar_sesion(self):
        self.usuario = None
        self.pantalla_acceso()

    def tabla_tab(self, tabs, titulo, columnas, cargar, modo):
        frame = ttk.Frame(tabs, padding=10)
        tabs.add(frame, text=titulo)
        tree = ttk.Treeview(frame, columns=columnas, show='headings', selectmode='browse')
        for col in columnas:
            tree.heading(col, text=col)
            tree.column(col, width=115, minwidth=65, anchor='center')
        tree.pack(fill='both', expand=True)
        botones = ttk.Frame(frame)
        botones.pack(fill='x', pady=10)
        ttk.Button(botones, text='Actualizar', command=lambda: self.actualizar(tree, cargar)).pack(side='left', padx=3)
        if modo in ('destinos', 'paquetes'):
            for texto, accion in [('Agregar', 'agregar'), ('Modificar', 'modificar'), ('Eliminar', 'eliminar')]:
                ttk.Button(botones, text=texto, command=lambda a=accion: self.operacion(modo, a, tree, cargar)).pack(side='left', padx=3)
            if modo == 'paquetes':
                ttk.Button(botones, text='Asociar destino', command=lambda: self.asociar(tree, cargar)).pack(side='left', padx=3)
        elif modo == 'reservas_cliente':
            ttk.Button(botones, text='Reservar paquete', command=lambda: self.reservar(tree, cargar)).pack(side='left', padx=3)
            ttk.Button(botones, text='Cancelar mi reserva', command=lambda: self.cancelar(tree, cargar, propio=True)).pack(side='left', padx=3)
        elif modo == 'reservas_admin':
            ttk.Button(botones, text='Reservar para mi cuenta', command=lambda: self.reservar(tree, cargar)).pack(side='left', padx=3)
            ttk.Button(botones, text='Cancelar reserva', command=lambda: self.cancelar(tree, cargar, propio=False)).pack(side='left', padx=3)
        self.actualizar(tree, cargar)

    def actualizar(self, tree, cargar):
        try:
            for row in tree.get_children():
                tree.delete(row)
            for fila in cargar():
                tree.insert('', 'end', values=fila)
        except (sqlite3.Error, ValueError) as exc:
            messagebox.showerror('Error al consultar', str(exc), parent=self)

    def seleccion_id(self, tree):
        seleccion = tree.selection()
        if not seleccion:
            messagebox.showwarning('Seleccion', 'Seleccione primero una fila.', parent=self)
            return None
        return int(tree.item(seleccion[0], 'values')[0])

    def cargar_destinos(self):
        return listar_destinos()

    def cargar_paquetes(self):
        return listar_paquetes()

    def cargar_reservas(self):
        with obtener_conexion() as conn:
            return conn.execute('''SELECT r.id, u.nombre, p.nombre, p.fecha, p.costo
                FROM reservas r JOIN usuarios u ON r.usuario_id=u.id
                JOIN paquetes p ON r.paquete_id=p.id ORDER BY r.id''').fetchall()

    def cargar_mis_reservas(self):
        with obtener_conexion() as conn:
            return conn.execute('''SELECT r.id, p.nombre, p.fecha, p.costo
                FROM reservas r JOIN paquetes p ON r.paquete_id=p.id
                WHERE r.usuario_id=? ORDER BY r.id''', (self.usuario[0],)).fetchall()

    def operacion(self, modo, accion, tree, cargar):
        if self.usuario[4] != 'administrador':
            return
        identificador = self.seleccion_id(tree) if accion != 'agregar' else None
        if accion != 'agregar' and identificador is None:
            return
        if accion == 'eliminar':
            if not messagebox.askyesno('Confirmar', f'Eliminar {modo} ID {identificador}?', parent=self):
                return
            funcion = eliminar_destino if modo == 'destinos' else eliminar_paquete
            try:
                funcion(identificador)
            except sqlite3.IntegrityError:
                messagebox.showerror('No permitido', 'Hay registros asociados.', parent=self)
        else:
            nombre = pedir_texto(self, 'Datos', 'Nombre:')
            if nombre is None:
                return
            if modo == 'destinos':
                pais = pedir_texto(self, 'Datos', 'Pais:')
                if pais is None:
                    return
                precio = pedir_numero(self, 'Datos', 'Precio:')
                if precio is None:
                    return
                if accion == 'agregar':
                    agregar_destino(nombre, pais, precio)
                else:
                    modificar_destino(identificador, nombre, pais, precio)
            else:
                fecha = pedir_texto(self, 'Datos', 'Fecha (YYYY-MM-DD):')
                if fecha is None:
                    return
                costo = pedir_numero(self, 'Datos', 'Costo:')
                if costo is None:
                    return
                cupos = pedir_numero(self, 'Datos', 'Cupos:', entero=True, cero=(accion == 'modificar'))
                if cupos is None:
                    return
                if accion == 'agregar':
                    agregar_paquete(nombre, fecha, costo, cupos)
                else:
                    modificar_paquete(identificador, nombre, fecha, costo, cupos)
        self.actualizar(tree, cargar)

    def asociar(self, tree, cargar):
        paquete_id = self.seleccion_id(tree)
        if paquete_id is None:
            return
        destinos = listar_destinos()
        if not destinos:
            messagebox.showwarning('Sin destinos', 'Registre primero un destino.', parent=self)
            return
        destino_id = pedir_numero(self, 'Asociar destino', 'ID del destino (revise la pestana Destinos):', entero=True)
        if destino_id is None:
            return
        try:
            agregar_destino_a_paquete(paquete_id, destino_id)
        except sqlite3.IntegrityError as exc:
            messagebox.showerror('Asociacion', str(exc), parent=self)
        self.actualizar(tree, cargar)

    def reservar(self, tree, cargar):
        paquete_id = pedir_numero(self, 'Nueva reserva', 'ID del paquete:', entero=True)
        if paquete_id is None:
            return
        try:
            ok = crear_reserva(self.usuario[0], paquete_id)
            if ok:
                messagebox.showinfo('Reserva', 'Reserva registrada con tu cuenta.', parent=self)
            else:
                messagebox.showwarning('Reserva', 'No quedan cupos o el paquete no existe.', parent=self)
        except sqlite3.Error as exc:
            messagebox.showerror('Reserva', str(exc), parent=self)
        self.actualizar(tree, cargar)

    def cancelar(self, tree, cargar, propio):
        reserva_id = self.seleccion_id(tree)
        if reserva_id is None or not messagebox.askyesno('Confirmar', 'Cancelar esta reserva?', parent=self):
            return
        conn = obtener_conexion()
        try:
            conn.execute('BEGIN IMMEDIATE')
            if propio:
                fila = conn.execute('SELECT paquete_id FROM reservas WHERE id=? AND usuario_id=?',
                                    (reserva_id, self.usuario[0])).fetchone()
            else:
                fila = conn.execute('SELECT paquete_id FROM reservas WHERE id=?', (reserva_id,)).fetchone()
            if fila is None:
                conn.rollback()
                messagebox.showwarning('Reserva', 'No existe o no te pertenece.', parent=self)
                return
            if propio:
                conn.execute('DELETE FROM reservas WHERE id=? AND usuario_id=?', (reserva_id, self.usuario[0]))
            else:
                conn.execute('DELETE FROM reservas WHERE id=?', (reserva_id,))
            conn.execute('UPDATE paquetes SET cupos=cupos+1 WHERE id=?', (fila[0],))
            conn.commit()
            messagebox.showinfo('Reserva', 'Reserva cancelada y cupo devuelto.', parent=self)
        except sqlite3.Error as exc:
            conn.rollback()
            messagebox.showerror('Reserva', str(exc), parent=self)
        finally:
            conn.close()
        self.actualizar(tree, cargar)


if __name__ == '__main__':
    ViajesApp().mainloop()
