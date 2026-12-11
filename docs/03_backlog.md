Product Backlog
ID	RF	Historia de usuario	Criterios de aceptación	Responsable	Prioridad	Sprint
HU-01	RF-01	Como cliente quiero registrarme para acceder al sistema.	Se guarda el usuario.
No se aceptan correos repetidos.	William Jara	Alta	1
HU-02	RF-02	Como cliente quiero iniciar sesión para acceder a las funcionalidades del sistema.	Con credenciales válidas se accede al sistema.
Con credenciales inválidas se muestra un mensaje de error.	William Jara	Alta	1
HU-03	RF-03	Como administrador quiero agregar destinos turísticos para ofrecer nuevas alternativas de viaje.	El destino queda registrado correctamente.	Marta Escobar	Alta	2
HU-04	RF-04	Como administrador quiero listar destinos turísticos para consultar la oferta disponible.	El sistema muestra todos los destinos registrados.	Marta Escobar	Alta	2
HU-05	RF-05	Como administrador quiero modificar destinos turísticos para mantener la información actualizada.	Los cambios realizados se reflejan correctamente en el sistema.	Marta Escobar	Alta	2
HU-06	RF-06	Como administrador quiero eliminar destinos turísticos para retirar información obsoleta.	El destino desaparece del listado después de la eliminación.	Marta Escobar	Alta	2
HU-07	RF-07	Como administrador quiero agregar paquetes turísticos para ofrecer servicios de viaje a los clientes.	El paquete queda registrado correctamente.	William Jara	Alta	2
HU-08	RF-08	Como administrador quiero listar paquetes turísticos para revisar la oferta disponible.	El sistema muestra todos los paquetes registrados.	Marta Escobar	Alta	2
HU-09	RF-09	Como administrador quiero modificar paquetes turísticos para actualizar fechas, costos u otras características.	Los cambios se reflejan correctamente en el sistema.	William Jara	Alta	2
HU-10	RF-10	Como administrador quiero eliminar paquetes turísticos para retirar ofertas que ya no se encuentran disponibles.	El paquete deja de aparecer en los listados.	Marta Escobar	Alta	2
HU-11	RF-11	Como cliente quiero registrar reservas para asegurar mi participación en un viaje.	La reserva queda asociada al usuario y a un paquete existente.	William Jara	Alta	2
HU-12	RF-12	Como cliente quiero consultar mis reservas para revisar la información de mis viajes.	El sistema muestra las reservas registradas.	Marta Escobar	Media	2
HU-13	RF-13	Como cliente quiero cancelar reservas para desistir de un viaje cuando sea necesario.	La reserva deja de aparecer después de la cancelación.	William Jara	Media	2
HU-14	RF-14	Como administrador quiero asociar destinos a un paquete turístico para construir ofertas de viaje más completas.	Se pueden vincular uno o más destinos a un paquete turístico.	Marta Escobar	Media	2
HU-15	RF-15	Como administrador quiero definir la cantidad de cupos de un paquete turístico para controlar la disponibilidad de reservas.	El paquete almacena un número máximo de cupos.	William Jara	Media	2
HU-16	RF-16	Como administrador quiero administrar destinos y paquetes para mantener control sobre la información del sistema.	Solo los administradores pueden crear, modificar o eliminar destinos y paquetes.	William Jara	Alta	2
HU-17	RF-17	Como cliente quiero recibir un comprobante al registrar una reserva para contar con evidencia de la operación realizada.	El sistema muestra o genera un comprobante después de registrar la reserva.	William Jara	Media	2
Sprint 1
Objetivo
Implementar la persistencia de datos y los mecanismos de acceso al sistema.

Historias Incluidas
HU-01: Registro de usuarios.
HU-02: Inicio de sesión.
Tareas
Tarea	Responsable
Levantamiento de requerimientos funcionales y no funcionales	William Jara
Diseño inicial de la base de datos SQLite	William Jara
Creación de tablas de usuarios, destinos, paquetes y reservas	William Jara
Implementación de la conexión a base de datos	William Jara
Desarrollo del registro de usuarios	William Jara
Desarrollo del inicio de sesión	William Jara
Implementación del cifrado de contraseñas mediante bcrypt	William Jara
Revisión y validación de requerimientos	Marta Escobar
Apoyo en documentación inicial	Marta Escobar
Resultado Esperado
Usuarios registrados correctamente.
Inicio de sesión funcionando.
Base de datos operativa.
Contraseñas almacenadas mediante bcrypt.
Sprint 2
Objetivo
Implementar las funcionalidades principales del sistema para la administración de viajes y reservas turísticas.

Historias Incluidas
HU-03 al HU-06: Gestión de destinos turísticos.
HU-07 al HU-10: Gestión de paquetes turísticos.
HU-11 al HU-13: Gestión de reservas.
HU-14: Asociación de destinos a paquetes turísticos.
HU-15: Definición de cupos disponibles.
HU-16: Control de acceso administrativo.
HU-17: Generación de comprobantes.
Tareas
Tarea	Responsable
Desarrollo CRUD de destinos turísticos	Marta Escobar
Desarrollo CRUD de paquetes turísticos	William Jara
Desarrollo CRUD de reservas	William Jara
Asociación de destinos a paquetes turísticos	William Jara
Definición de cupos para paquetes turísticos	William Jara
Generación de comprobantes de reserva	William Jara
Diseño y validación del Diagrama de Casos de Uso	Marta Escobar
Diseño y validación del Diagrama de Clases UML	Marta Escobar
Diseño y validación del BPMN	William Jara
Elaboración del informe técnico	Marta Escobar
Pruebas funcionales del sistema	William Jara y Marta Escobar
Corrección de errores detectados	William Jara y Marta Escobar
Resultado Esperado
Gestión completa de destinos turísticos.
Gestión completa de paquetes turísticos.
Gestión completa de reservas.
Sistema validado y listo para entrega.
Documentación finalizada.