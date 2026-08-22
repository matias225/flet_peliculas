import flet as ft

def crear_navbar(navegar):
    return ft.Row(
        controls=[
            ft.Text(
                "🎬 Flet Películas",
                size=22,
                weight=ft.FontWeight.BOLD,
            ),
            ft.Container(expand=True),
            ft.TextButton(
                "Inicio",
                icon=ft.Icons.HOME,
                on_click=lambda e: navegar("home"),
            ),
            ft.TextButton(
                "Agregar Película",
                icon=ft.Icons.ADD,
                on_click=lambda e: navegar("agregar"),
            ),
        ],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
