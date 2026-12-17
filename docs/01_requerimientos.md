# Requerimientos - Agencia de Viajes Viajes Aventura

## Requerimientos funcionales

| ID | Módulo | Descripción | Prioridad | Criterio de aceptación |
|---|---|---|---|---|
| RF-01 | Usuarios | El sistema debe permitir registrar usuarios. | Alta | Al ingresar nombre, correo y contraseña válidos, el usuario queda registrado en la base de datos. |
| RF-02 | Autenticación | El sistema debe permitir el inicio de sesión mediante correo y contraseña. | Alta | Con credenciales correctas se accede al menú principal. Con credenciales incorrectas se muestra un mensaje de error y no se permite el acceso. |
| RF-03 | Destinos | El sistema debe permitir crear destinos turísticos. | Alta | El administrador puede registrar un destino indicando nombre, país y precio. |
| RF-04 | Destinos | El sistema debe permitir listar destinos turísticos. | Alta | El sistema muestra todos los destinos registrados. |
| RF-05 | Destinos | El sistema debe permitir modificar destinos turísticos. | Alta | El administrador puede actualizar la información de un destino existente. |
| RF-06 | Destinos | El sistema debe permitir eliminar destinos turísticos. | Alta | El administrador puede eliminar un destino registrado previa confirmación. |
| RF-07 | Paquetes | El sistema debe permitir crear paquetes turísticos. | Alta | El administrador puede registrar un paquete indicando nombre, fecha y costo. |
| RF-08 | Paquetes | El sistema debe permitir listar paquetes turísticos. | Alta | El sistema muestra todos los paquetes registrados. |
| RF-09 | Paquetes | El sistema debe permitir modificar paquetes turísticos. | Alta | El administrador puede actualizar la información de un paquete existente. |
| RF-10 | Paquetes | El sistema debe permitir eliminar paquetes turísticos. | Alta | El administrador puede eliminar un paquete registrado previa confirmación. |
| RF-11 | Reservas | El sistema debe permitir registrar reservas. | Alta | Un usuario puede crear una reserva asociando un paquete turístico existente. |
| RF-12 | Reservas | El sistema debe permitir consultar reservas. | Alta | El sistema muestra las reservas registradas junto con los datos del usuario y del paquete asociado. |
| RF-13 | Reservas | El sistema debe permitir cancelar reservas. | Media | El usuario puede cancelar una reserva existente previa confirmación. |
| RF-14 | Paquetes | El sistema debe permitir al administrador asociar uno o más destinos a un paquete turístico. | Media | El administrador puede seleccionar uno o más destinos y vincularlos a un paquete registrado. |
| RF-15 | Paquetes | El sistema debe permitir al administrador definir la cantidad de cupos de un paquete turístico. | Media | El administrador puede establecer un número máximo de cupos para cada paquete. |
| RF-16 | Seguridad | El sistema debe permitir al administrador, y no al cliente, crear, modificar y eliminar destinos y paquetes. | Alta | Un cliente autenticado no puede acceder a las opciones administrativas del sistema. |
| RF-17 | Reservas | El sistema debe generar un comprobante al registrar una reserva. | Media | Después de registrar una reserva se muestra o genera un comprobante con los datos de la reserva. |

## Requerimientos no funcionales

| ID | Atributo | Especificación | Prioridad | Cómo se verifica |
|---|---|---|---|---|
| RNF-01 | Plataforma | El sistema debe ejecutarse utilizando Python 3. | Alta | La aplicación funciona correctamente en un entorno Python 3. |
| RNF-02 | Persistencia | El sistema debe utilizar SQLite como sistema gestor de base de datos. | Alta | Existe una base de datos SQLite que almacena usuarios, destinos, paquetes y reservas. |
| RNF-03 | Usabilidad | El sistema debe mostrar menús de consola con opciones numeradas y un mensaje de error cuando la opción no existe. | Media | Al ingresar una opción inválida, el sistema muestra un mensaje de error y solicita una nueva selección. |
| RNF-04 | Seguridad | El sistema debe proteger las contraseñas mediante algoritmos de cifrado seguros. | Alta | Se revisa la base de datos y las contraseñas no se encuentran almacenadas en texto plano. |
| RNF-05 | Seguridad | El sistema debe limitar los intentos fallidos de autenticación. | Alta | Después de tres intentos incorrectos, el sistema bloquea el acceso y solicita reiniciar la aplicación. |
| RNF-06 | Integridad | El sistema debe mantener la integridad de los datos almacenados. | Alta | No es posible crear reservas asociadas a usuarios o paquetes inexistentes. |
| RNF-07 | Validación | El sistema debe validar los datos ingresados antes de almacenarlos. | Alta | El sistema rechaza correos inválidos, precios negativos y datos incorrectos. |
| RNF-08 | Arquitectura | El sistema debe estar organizado mediante una estructura modular separando dominio, persistencia, seguridad y operaciones CRUD. | Media | El código fuente se encuentra organizado en carpetas independientes según cada responsabilidad. |
