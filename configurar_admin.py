import json
import getpass
import bcrypt
from pathlib import Path

# Carpeta principal del proyecto
BASE_DIR = Path(__file__).resolve().parent

# Archivo donde se guardará el hash administrativo
CONFIG_PATH = BASE_DIR / "datos" / "admin_config.json"


def configurar_administrador():
    print("\n====================================")
    print(" CONFIGURACION ADMINISTRATIVA")
    print(" VIAJES AVENTURA")
    print("====================================\n")

    # Crear carpeta datos si no existe
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Evitar sobrescribir una configuración existente
    if CONFIG_PATH.exists():
        print("Ya existe un codigo administrativo configurado.")
        print("No se permite reemplazarlo desde este instalador.")
        return

    # Solicitar codigo
    codigo = getpass.getpass("Ingrese un codigo administrativo: ")

    if len(codigo) < 8:
        print("ERROR: El codigo debe tener al menos 8 caracteres.")
        return

    # Confirmar codigo
    confirmacion = getpass.getpass("Confirme el codigo administrativo: ")

    if codigo != confirmacion:
        print("ERROR: Los codigos no coinciden.")
        return

    # Generar hash bcrypt
    hash_codigo = bcrypt.hashpw(
        codigo.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    # Guardar configuracion
    configuracion = {
        "admin_hash": hash_codigo
    }

    with open(CONFIG_PATH, "w", encoding="utf-8") as archivo:
        json.dump(configuracion, archivo, indent=4)

    print("\nCodigo administrativo configurado correctamente.")
    print("El hash fue almacenado de forma local.")
    print("Ya puede ejecutar interfaz.py.")


if __name__ == "__main__":
    configurar_administrador()