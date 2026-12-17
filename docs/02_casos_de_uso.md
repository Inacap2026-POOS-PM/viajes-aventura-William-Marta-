# Casos de uso

## Actores

| Actor | Qué viene a hacer |
|---|---|
| Administrador | Gestionar destinos turísticos, paquetes turísticos y configuraciones administrativas del sistema. |
| Cliente | Registrarse, iniciar sesión y gestionar reservas turísticas. |

## Diagrama

![Diagrama de casos de uso de Viajes Aventura](img/casos_de_uso.png)

## Trazabilidad

| Caso de uso | Actor | RF que cubre |
|---|---|---|
| CU-01 Registrar usuario | Cliente | RF-01 |
| CU-02 Iniciar sesión | Cliente, Administrador | RF-02 |
| CU-03 Agregar destino | Administrador | RF-03 |
| CU-04 Listar destinos | Administrador | RF-04 |
| CU-05 Modificar destino | Administrador | RF-05 |
| CU-06 Eliminar destino | Administrador | RF-06 |
| CU-07 Agregar paquete | Administrador | RF-07 |
| CU-08 Listar paquetes | Administrador | RF-08 |
| CU-09 Modificar paquete | Administrador | RF-09 |
| CU-10 Eliminar paquete | Administrador | RF-10 |
| CU-11 Crear reserva | Cliente | RF-11 |
| CU-12 Consultar reserva | Cliente | RF-12 |
| CU-13 Cancelar reserva | Cliente | RF-13 |
| CU-14 Asociar destinos a paquete | Administrador | RF-14 |
| CU-15 Definir cupos | Administrador | RF-15 |
| CU-17 Generar comprobante | Cliente | RF-17 |
| CU-03 Agregar destino; CU-05 Modificar destino; CU-06 Eliminar destino; CU-07 Agregar paquete; CU-09 Modificar paquete; CU-10 Eliminar paquete | Administrador | RF-16 |

## Relaciones del diagrama

- **Asociaciones:** líneas continuas sin flecha entre cada actor y sus casos de uso.
- **RF-16:** se refleja mediante las operaciones administrativas asignadas exclusivamente al Administrador.
- **Comprobante (RF-17):** se genera al registrar una reserva, no como acción opcional.
