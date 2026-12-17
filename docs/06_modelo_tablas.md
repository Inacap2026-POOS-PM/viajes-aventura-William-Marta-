# Modelo de Tablas

## Descripción

El modelo de tablas representa la estructura de almacenamiento de datos utilizada por el sistema Viajes Aventura. Incluye las tablas principales, claves primarias (PK), claves foráneas (FK) y las relaciones entre usuarios, destinos, paquetes y reservas.

Debido a que un paquete puede contener varios destinos y un destino puede formar parte de distintos paquetes, se incorporó la tabla intermedia `PAQUETE_DESTINO` para resolver la relación muchos a muchos.

Además, la tabla `PAQUETES` incorpora el atributo `cupos` para controlar la disponibilidad de reservas asociadas a cada paquete turístico.

## Diagrama

![Modelo de tablas de Viajes Aventura](img/modelo_tablas.png)
