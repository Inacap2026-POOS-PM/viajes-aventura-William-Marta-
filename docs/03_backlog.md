# Product Backlog

Cada historia está vinculada a un requerimiento funcional y asignada a uno de los dos sprints.

| ID | RF | Historia de usuario | Criterios de aceptación | Responsable | Prioridad | Sprint |
|---|---|---|---|---|---|---|
| HU-01 | RF-01 | Como cliente quiero registrarme para acceder al sistema. | Se guarda el usuario.<br>No se aceptan correos repetidos. | William Jara | Alta | 1 |
| HU-02 | RF-02 | Como cliente quiero iniciar sesión para acceder a las funcionalidades del sistema. | Con credenciales válidas se accede al sistema.<br>Con credenciales inválidas se muestra un mensaje de error. | William Jara | Alta | 1 |
| HU-03 | RF-03 | Como administrador quiero agregar destinos turísticos para ofrecer nuevas alternativas de viaje. | El destino queda registrado correctamente. | Marta Escobar | Alta | 2 |
| HU-04 | RF-04 | Como administrador quiero listar destinos turísticos para consultar la oferta disponible. | El sistema muestra todos los destinos registrados. | Marta Escobar | Alta | 2 |
| HU-05 | RF-05 | Como administrador quiero modificar destinos turísticos para mantener la información actualizada. | Los cambios realizados se reflejan correctamente en el sistema. | Marta Escobar | Alta | 2 |
| HU-06 | RF-06 | Como administrador quiero eliminar destinos turísticos para retirar información obsoleta. | El destino desaparece del listado después de la eliminación. | Marta Escobar | Alta | 2 |
| HU-07 | RF-07 | Como administrador quiero agregar paquetes turísticos para ofrecer servicios de viaje a los clientes. | El paquete queda registrado correctamente. | William Jara | Alta | 2 |
| HU-08 | RF-08 | Como administrador quiero listar paquetes turísticos para revisar la oferta disponible. | El sistema muestra todos los paquetes registrados. | Marta Escobar | Alta | 2 |
| HU-09 | RF-09 | Como administrador quiero modificar paquetes turísticos para actualizar fechas, costos u otras características. | Los cambios se reflejan correctamente en el sistema. | William Jara | Alta | 2 |
| HU-10 | RF-10 | Como administrador quiero eliminar paquetes turísticos para retirar ofertas que ya no se encuentran disponibles. | El paquete deja de aparecer en los listados. | Marta Escobar | Alta | 2 |
| HU-11 | RF-11 | Como cliente quiero registrar reservas para asegurar mi participación en un viaje. | La reserva queda asociada al usuario y a un paquete existente. | William Jara | Alta | 2 |
| HU-12 | RF-12 | Como cliente quiero consultar mis reservas para revisar la información de mis viajes. | El sistema muestra las reservas registradas. | Marta Escobar | Media | 2 |
| HU-13 | RF-13 | Como cliente quiero cancelar reservas para desistir de un viaje cuando sea necesario. | La reserva deja de aparecer después de la cancelación. | William Jara | Media | 2 |
| HU-14 | RF-14 | Como administrador quiero asociar destinos a un paquete turístico para construir ofertas de viaje más completas. | Se pueden vincular uno o más destinos a un paquete turístico. | Marta Escobar | Media | 2 |
| HU-15 | RF-15 | Como administrador quiero definir la cantidad de cupos de un paquete turístico para controlar la disponibilidad de reservas. | El paquete almacena un número máximo de cupos. | William Jara | Media | 2 |
| HU-16 | RF-16 | Como administrador quiero administrar destinos y paquetes para mantener control sobre la información del sistema. | Solo los administradores pueden crear, modificar o eliminar destinos y paquetes. | William Jara | Alta | 2 |
| HU-17 | RF-17 | Como cliente quiero recibir un comprobante al registrar una reserva para contar con evidencia de la operación realizada. | El sistema muestra o genera un comprobante después de registrar la reserva. | William Jara | Media | 2 |

## Distribución por sprint

- **Sprint 1:** HU-01 y HU-02. Base de datos, registro y autenticación.
- **Sprint 2:** HU-03 a HU-17. Destinos, paquetes, reservas, cupos, permisos y comprobantes.

Los responsables y el sprint de cada historia están especificados en la tabla principal, sin duplicar identificadores HU.
