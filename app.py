import flet as ft

from components.navbar import crear_navbar
from controllers.app_controller import AppController
from navigation.router import Router


def main(page: ft.Page):
    page.title = "🎞️ Flet Películas"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.BLUE_GREY_900

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    contenido = ft.Container(
        expand=True,
    )

    controller = AppController(
        page,
        contenido,
    )

    navbar = crear_navbar(
        controller.navegar
    )

    layout = ft.Column(
        controls=[
            navbar,
            contenido,
        ],
        expand=True,
    )

    page.add(layout)

    controller.navegar(
        Router.HOME
    )


ft.run(main)