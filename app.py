import flet as ft

from components.navbar import crear_navbar
from services.pelicula_service import obtener_por_id
from views.agregar_view import mostrar_agregar
from views.home_view import mostrar_home

def main(page: ft.Page):
    page.title = "🎞️ Flet Películas"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.BLUE_GREY_900

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    contenido = ft.Container(expand=True)

    def navegar(ruta):
        contenido.content = None

        if ruta == "home":
            mostrar_home(contenido, editar)
        elif ruta == "agregar":
            mostrar_agregar(
                page,
                contenido,
                lambda: navegar("home"),
            )

        page.update()

    def editar(id_pelicula):
        pelicula = obtener_por_id(id_pelicula)

        if pelicula is None:
            return

        mostrar_agregar(
            page,
            contenido,
            lambda: navegar("home"),
            pelicula,
        )

        page.update()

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