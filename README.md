# Viajes Aventura

Sistema de gestión de reservas turísticas desarrollado en Python para la asignatura Programación Orientada a Objetos.

## Integrantes

- William Vladimir Jara Gallardo
- Marta Escobar

## Roles del Equipo

| Integrante | Rol |
|------------|-----|
| William Vladimir Jara Gallardo | Líder del Proyecto y Desarrollador Backend |
| Marta Escobar | Analista Funcional, Documentación y Pruebas |

Líder del equipo: William Vladimir Jara Gallardo

## Tecnologías Utilizadas

- Python 3
- SQLite
- bcrypt
- Visual Studio Code
- Draw.io
- GitHub

## Funcionalidades Principales

- Registro de usuarios
- Inicio de sesión seguro
- Gestión de destinos turísticos
- Gestión de paquetes turísticos
- Gestión de reservas
- Persistencia de datos mediante SQLite
- Protección de contraseñas mediante bcrypt
- Control de acceso mediante autenticación

## Estructura del Proyecto

ViajesAventura/
│
├── main.py
│
├── dominio/
│   ├── usuario.py
│   ├── destino.py
│   ├── paquete.py
│   └── reserva.py
│
├── crud/
│   ├── crud_usuario.py
│   ├── crud_destino.py
│   ├── crud_paquete.py
│   └── crud_reserva.py
│
├── persistencia/
│   ├── conexion.py
│   ├── repositorio_usuario.py
│   ├── repositorio_destino.py
│   ├── repositorio_paquete.py
│   └── repositorio_reserva.py
│
├── seguridad/
│   ├── autenticacion.py
│   └── hash_password.py
│
├── datos/
│   └── viajes_aventura.db
│
└── README.md

## Metodología de Trabajo

El desarrollo se realizó utilizando la metodología Scrum mediante:

- Product Backlog
- Sprint Backlog
- Asignación de responsables
- Desarrollo incremental
- Modelado BPMN

## Instalación

Instalar dependencias:

python -m pip install -r requirements.txt

## Ejecución

python main.py

## Documentación

El proyecto incluye:

- Requerimientos funcionales
- Requerimientos no funcionales
- Diagrama de casos de uso
- Diagrama de clases UML
- BPMN
- Product Backlog
- Sprint Backlog
- Informe técnico