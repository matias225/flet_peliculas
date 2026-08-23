import flet as ft

from components.navbar import crear_navbar
from services.pelicula_service import (
    eliminar_pelicula,
    obtener_por_id,
)
from views.agregar_view import mostrar_agregar
from views.home_view import mostrar_home


def main(page: ft.Page):
    page.title = "🎞️ Flet Películas"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.BLUE_GREY_900

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    contenido = ft.Container(
        expand=True,
    )

    def cerrar_dialogo(dialogo):
        dialogo.open = False
        page.update()

    def mostrar_mensaje(titulo, mensaje):
        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text(titulo),
            content=ft.Text(mensaje),
            actions=[
                ft.TextButton(
                    "Aceptar",
                    on_click=lambda e: cerrar_dialogo(dialogo),
                ),
            ],
        )

        page.show_dialog(dialogo)

    def navegar(ruta, mensaje=None):
        contenido.content = None

        if ruta == "home":
            mostrar_home(
                page,
                contenido,
                editar,
                eliminar,
                actualizar,
            )

            if mensaje:
                mostrar_mensaje(
                    "Operación realizada",
                    mensaje,
                )

        elif ruta == "agregar":
            mostrar_agregar(
                page,
                contenido,
                lambda mensaje=None: navegar("home", mensaje),
            )

        page.update()

    def editar(id_pelicula):
        pelicula = obtener_por_id(id_pelicula)

        if pelicula is None:
            mostrar_mensaje(
                "Error",
                "No se encontró la película.",
            )
            return

        mostrar_agregar(
            page,
            contenido,
            lambda mensaje=None: navegar("home", mensaje),
            pelicula,
        )

        page.update()

    def actualizar():
        navegar("home")

    def eliminar(id_pelicula):
        pelicula = obtener_por_id(id_pelicula)

        if pelicula is None:
            mostrar_mensaje(
                "Error",
                "No se encontró la película.",
            )
            return

        def cancelar(e):
            cerrar_dialogo(dialogo)

        def confirmar(e):
            resultado = eliminar_pelicula(id_pelicula)

            cerrar_dialogo(dialogo)

            if resultado:
                navegar(
                    "home",
                    "Película eliminada correctamente.",
                )
            else:
                mostrar_mensaje(
                    "Error",
                    "No se pudo eliminar la película.",
                )

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text(
                "Eliminar película",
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

        page.show_dialog(dialogo)

    navbar = crear_navbar(navegar)

    layout = ft.Column(
        controls=[
            navbar,
            contenido,
        ],
        expand=True,
    )

    page.add(layout)

    navegar("home")


ft.run(main)