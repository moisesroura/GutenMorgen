"""HelloWorld.py - Ejemplo mínimo para ejecutar desde GitHub Actions."""

import os
from datetime import datetime
from zoneinfo import ZoneInfo


def main():
    ahora = datetime.now(ZoneInfo("Europe/Madrid"))

    # GitHub Actions define esta variable; en tu ordenador no existe.
    origen = os.getenv("GITHUB_EVENT_NAME", "ejecución local")

    print("¡Hola, mundo!")
    print(f"Fecha y hora (Madrid): {ahora:%d/%m/%Y %H:%M:%S}")
    print(f"Lanzado por: {origen}")


if __name__ == "__main__":
    main()
