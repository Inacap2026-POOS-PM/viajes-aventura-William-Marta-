# Viajes Aventura

Sistema de gestión de reservas turísticas desarrollado en **Python** para la asignatura **Programación Orientada a Objetos** de INACAP. Permite administrar destinos, paquetes y reservas mediante una interfaz gráfica con Tkinter y almacenamiento local en SQLite.

## Responsable actual

**William Vladimir Jara Gallardo**: coordinación, desarrollo e integración, pruebas, documentación y entrega final. El proyecto continúa de forma individual; el historial de contribuciones anteriores se conserva en Git.

## Tecnologías utilizadas

- Python 3 y Tkinter: lógica e interfaz gráfica.
- SQLite: persistencia de datos.
- bcrypt: protección de contraseñas.
- PyInstaller: preparación de un ejecutable para Windows.
- Visual Studio Code: desarrollo.
- Draw.io: diagramas.
- GitHub: control de versiones y respaldo.

## Funcionalidades principales

- Registro e inicio de sesión de usuarios.
- Separación de funciones para **cliente** y **administrador**.
- Gestión de destinos y paquetes turísticos (crear, consultar, modificar y eliminar).
- Asociación de varios destinos a un paquete.
- Definición y consulta de cupos disponibles.
- Creación de reservas asociadas a la cuenta autenticada.
- Rechazo de reservas cuando no quedan cupos.
- Cancelación de reservas con devolución del cupo.
- Persistencia local con SQLite y contraseñas protegidas con bcrypt.
- Interfaz gráfica en Tkinter.

> **Comprobantes:** RF-17 contempla generar o mostrar un comprobante al registrar una reserva. Su implementación efectiva debe comprobarse en la interfaz antes de darla por finalizada.

## Estructura del proyecto

```text
ViajesAventura/
|-- main.py
|-- interfaz.py
|-- README.md
|-- requirements.txt
|-- .gitignore
|-- estructura.txt
|-- evaluacion 4 VA.docx
|-- dominio/
|   |-- usuario.py
|   |-- destino.py
|   |-- paquete.py
|   `-- reserva.py
|-- crud/
|   |-- crud_usuario.py
|   |-- crud_destino.py
|   |-- crud_paquete.py
|   `-- crud_reserva.py
|-- persistencia/
|   |-- conexion.py
|   |-- repositorio_usuario.py
|   |-- repositorio_destino.py
|   |-- repositorio_paquete.py
|   `-- repositorio_reserva.py
|-- seguridad/
|   |-- autenticacion.py
|   `-- hash_password.py
|-- datos/
|   `-- .gitkeep
|-- docs/
|   |-- img/
|   |   |-- bpmn.png
|   |   |-- casos_de_uso.png
|   |   |-- clases.png
|   |   `-- modelo_tablas.png
|   |-- 01_requerimientos.md
|   |-- 02_casos_de_uso.md
|   |-- 03_backlog.md
|   |-- 04_bpmn.md
|   |-- 05_clases.md
|   |-- 06_modelo_tablas.md
|   `-- 07_carta_gantt.md
`-- Vitacora de uso de la IA/
    `-- VitacoraUsoIA.txt
```

La base de datos `datos/viajes_aventura.db` se genera y utiliza **localmente**. No debe subirse a GitHub. Las carpetas `__pycache__/`, `build/` y `dist/` también deben mantenerse fuera del repositorio de código fuente.

## Instalación

1. Descargar o clonar el repositorio y abrir su carpeta principal en Visual Studio Code.
2. Tener instalado Python 3 y comprobarlo con:

   
   python --version
   

3. Instalar las dependencias:

  
   a. python -m pip install -r requirements.txt
   
   b. powershell -ExecutionPolicy Bypass -File .\instalar_y_crear_exe.ps1

   c.python configurar_admin.py

## Ejecución

**Interfaz gráfica (recomendada):**

```powershell
python interfaz.py
```

**Versión por consola:**

```powershell
python main.py
```

La aplicación gráfica inicializa las tablas necesarias al abrirse. Los datos quedan guardados en la base SQLite local.

## Configuración del acceso administrativo

El registro de una cuenta con rol `administrador` requiere un **código de autorización** adicional. No se debe guardar ese código ni su hash real en archivos publicados en GitHub.

En PowerShell, desde la carpeta del proyecto, configura el hash para la sesión actual:

```powershell
$env:VIAJES_ADMIN_HASH = python -c "import bcrypt,getpass; p=getpass.getpass('Codigo administrativo: '); print(bcrypt.hashpw(p.encode('utf-8'),bcrypt.gensalt()).decode('utf-8'))"
```

Luego ejecuta `python interfaz.py` **en la misma terminal**. Durante el registro, selecciona `administrador` e introduce el código elegido. Para iniciar sesión posteriormente, utiliza el correo y la contraseña de esa cuenta, seleccionando el rol correspondiente.

**Importante:** esta variable no persiste al cerrar PowerShell ni se descarga desde GitHub. Debe configurarse de nuevo en cada sesión o instalación donde se vayan a registrar administradores. Las cuentas ya registradas permanecen en la base de datos local, pero esa base no forma parte del repositorio.

## Comprobaciones recomendadas

1. Registrar un cliente e iniciar sesión.
2. Registrar un administrador con el código de autorización correcto; comprobar que un código incorrecto se rechaza.
3. Crear destinos y paquetes, y asociar dos destinos al mismo paquete.
4. Crear reservas y comprobar el descuento de cupos; verificar el rechazo cuando llegan a cero.
5. Cancelar una reserva y comprobar que se devuelve el cupo.
6. Cerrar y volver a abrir la aplicación para verificar la persistencia local.

## Metodología y documentación

El proyecto se organizó mediante **Scrum**, con Product Backlog, Sprint Backlog, dos sprints y desarrollo incremental. La documentación se encuentra en `docs/` e incluye requerimientos funcionales y no funcionales, casos de uso, diagramas UML, BPMN, modelo de tablas, backlog y Carta Gantt. El informe técnico se encuentra en `evaluacion 4 VA.docx` y la bitácora de IA en su carpeta correspondiente.

## Ejecutable de Windows

El proyecto contempla la distribución mediante PyInstaller. Si se genera `ViajesAventura.exe`, debe probarse por separado en Windows, verificando la creación de la base de datos y el registro administrativo. El ejecutable generado localmente no se incluye en este repositorio de código fuente.
