import sys
import os

# ------------------------------------------------------------
# PASO 0: calcular rutas primero (esto es solo os.path, no puede
# fallar ni depende de nada externo, así que va antes que todo)
# ------------------------------------------------------------
if getattr(sys, "frozen", False):
    directorio_base = os.path.dirname(sys.executable)
else:
    directorio_base = os.path.dirname(os.path.abspath(__file__))

ruta_log = os.path.join(directorio_base, "error_log.txt")
ruta_consola = os.path.join(directorio_base, "console_log.txt")

# ------------------------------------------------------------
# PASO 1: si la app corre como ejecutable "sin consola" (windowed),
# Windows no le da stdout/stderr reales -> son None. Librerías como
# uvicorn asumen que siempre existen (para chequear isatty, imprimir
# tracebacks, etc.) y explotan si no.
#
# En vez de mandar todo a os.devnull (que lo BORRA sin dejar rastro),
# lo mandamos a un archivo: así evitamos el crash Y además capturamos
# cualquier error que uvicorn escriba directo a stderr, que es la
# única forma de ver esos errores cuando no hay consola.
# ------------------------------------------------------------
if sys.stdout is None:
    sys.stdout = open(ruta_consola, "a", encoding="utf-8", buffering=1)
if sys.stderr is None:
    sys.stderr = sys.stdout

import logging

# ------------------------------------------------------------
# PASO 2: configurar logging (para nuestros propios logging.exception)
# ANTES de importar cualquier módulo propio (config, database, etc.)
# que pueda fallar
# ------------------------------------------------------------

logging.basicConfig(
    filename=ruta_log,
    filemode="w",
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
)


def log_excepcion_no_capturada(exc_type, exc_value, exc_tb):
    logging.critical(
        "Excepcion no capturada",
        exc_info=(exc_type, exc_value, exc_tb),
    )


sys.excepthook = log_excepcion_no_capturada

# ------------------------------------------------------------
# PASO 2: recién ahora importamos todo lo demás. Si algo explota
# acá (por ejemplo config.py sin DATABASE_URL), sys.excepthook
# ya está activo y lo va a dejar registrado en error_log.txt
# ------------------------------------------------------------
import socket

import flet as ft

from components.navbar import crear_navbar
from controllers.app_controller import AppController
from navigation.router import Router


def get_local_ip():
    try:
        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_DGRAM,
        )
        sock.connect(("8.8.8.8", 80))
        ip = sock.getsockname()[0]
        sock.close()
        return ip

    except Exception:
        return "127.0.0.1"


def main(page: ft.Page):
    try:
        page.title = "Flet Peliculas"
        page.theme_mode = ft.ThemeMode.DARK
        page.bgcolor = ft.Colors.BLUE_GREY_900

        page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        page.vertical_alignment = ft.MainAxisAlignment.CENTER

        contenido = ft.Container(expand=True)

        controller = AppController(page, contenido)
        navbar = crear_navbar(controller.navegar)
        layout = ft.Column(
            controls=[
                navbar,
                contenido,
            ],
            expand=True,
        )

        page.add(layout)
        controller.navegar(Router.HOME)
    except Exception:
        logging.exception("Error dentro de main(page)")
        raise


if __name__ == "__main__":
    PUERTO = 8550

    # flet pack empaqueta el cliente de escritorio de Flet, no el
    # stack de servidor web (uvicorn/fastapi + flet_web/web). Por eso,
    # cuando corremos como .exe empaquetado, usamos modo escritorio
    # (FLET_APP) por defecto. Cuando corremos "python app.py" en
    # desarrollo, por defecto usamos el navegador (Fase 16).
    #
    # Para forzar modo escritorio también en desarrollo (sin empaquetar,
    # como funcionaba antes de la Fase 16), corré:
    #   set FLET_MODO=escritorio
    #   python app.py
    # (en PowerShell: $env:FLET_MODO="escritorio")
    empaquetado = getattr(sys, "frozen", False)
    modo_forzado = os.getenv("FLET_MODO", "").strip().lower()

    usar_escritorio = empaquetado or modo_forzado == "escritorio"

    try:
        if usar_escritorio:
            logging.info("Iniciando en modo escritorio")
            ft.run(
                main,
                view=ft.AppView.FLET_APP,
            )
        else:
            local_ip = get_local_ip()

            print("=" * 40)
            print("Servidor Flet ejecutandose...")
            print(f"Local: http://localhost:{PUERTO}")
            print(f"Red:   http://{local_ip}:{PUERTO}")
            print(f"Log:   {ruta_log}")
            print("=" * 40)

            ft.run(
                main,
                host="0.0.0.0",
                port=PUERTO,
                view=ft.AppView.WEB_BROWSER,
            )
    except Exception:
        logging.exception("Error al iniciar Flet")
        raise