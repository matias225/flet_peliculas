import flet as ft

from navigation.router import Router
from services.pelicula_service import (
    eliminar_pelicula,
    obtener_por_id,
)
from views.agregar_view import mostrar_agregar
from views.home_view import mostrar_home

from utils.mensajes import (
    TITULO_ERROR,
    TITULO_ELIMINAR_PELICULA,
    TITULO_OPERACION_REALIZADA,
)

class AppController:

    def __init__(
        self,
        page,
        contenido,
    ):
        self.page = page
        self.contenido = contenido

    def cerrar_dialogo(self, dialogo):
        dialogo.open = False
        self.page.update()

    def mostrar_mensaje(
        self,
        titulo,
        mensaje,
    ):
        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text(titulo),
            content=ft.Text(mensaje),
            actions=[
                ft.TextButton(
                    "Aceptar",
                    on_click=lambda e: self.cerrar_dialogo(
                        dialogo
                    ),
                ),
            ],
        )

        self.page.show_dialog(dialogo)

    def navegar(
        self,
        ruta,
        mensaje=None,
    ):
        self.contenido.content = None

        if ruta == Router.HOME:

            mostrar_home(
                self.page,
                self.contenido,
                self.editar,
                self.eliminar,
                self.actualizar,
            )

            if mensaje:
                self.mostrar_mensaje(
                    TITULO_OPERACION_REALIZADA,
                    mensaje,
                )

        elif ruta == Router.AGREGAR:

            mostrar_agregar(
                self.page,
                self.contenido,
                lambda mensaje=None: self.navegar(
                    Router.HOME,
                    mensaje,
                ),
            )

        self.page.update()

    def editar(
        self,
        id_pelicula,
    ):
        resultado = obtener_por_id(
            id_pelicula
        )

        if not resultado.exito:
            self.mostrar_mensaje(
                TITULO_ERROR,
                resultado.mensaje,
            )
            return

        pelicula = resultado.datos

        mostrar_agregar(
            self.page,
            self.contenido,
            lambda mensaje=None: self.navegar(
                Router.HOME,
                mensaje,
            ),
            pelicula,
        )

        self.page.update()

    def actualizar(self):
        self.navegar(
            Router.HOME
        )

    def eliminar(
        self,
        id_pelicula,
    ):
        resultado = obtener_por_id(
            id_pelicula
        )

        if not resultado.exito:
            self.mostrar_mensaje(
                TITULO_ERROR,
                resultado.mensaje,
            )
            return

        pelicula = resultado.datos

        def cancelar(e):
            self.cerrar_dialogo(
                dialogo
            )

        def confirmar(e):
            resultado_eliminacion = eliminar_pelicula(
                id_pelicula
            )

            self.cerrar_dialogo(
                dialogo
            )

            if resultado_eliminacion.exito:

                self.navegar(
                    Router.HOME,
                    resultado_eliminacion.mensaje,
                )

            else:

                self.mostrar_mensaje(
                    TITULO_ERROR,
                    resultado_eliminacion.mensaje,
                )

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text(
                TITULO_ELIMINAR_PELICULA,
                weight=ft.FontWeight.BOLD,
            ),
            content=ft.Text(
                f'¿Estás seguro de que querés eliminar "{pelicula.titulo}"?'
            ),
            actions=[
                ft.TextButton(
                    "Cancelar",
                    on_click=cancelar,
                ),
                ft.Button(
                    "Eliminar",
                    icon=ft.Icons.DELETE,
                    on_click=confirmar,
                ),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )

        self.page.show_dialog(
            dialogo
        )
