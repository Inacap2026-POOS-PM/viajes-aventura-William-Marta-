import sqlite3
import sys
from pathlib import Path


def obtener_conexion():

    if getattr(sys, "frozen", False):
        carpeta_base = Path(sys.executable).parent
    else:
        carpeta_base = Path(__file__).resolve().parent.parent

    carpeta_datos = carpeta_base / "datos"

    carpeta_datos.mkdir(
        parents=True,
        exist_ok=True
    )

    ruta_bd = carpeta_datos / "viajes_aventura.db"

    return sqlite3.connect(ruta_bd)