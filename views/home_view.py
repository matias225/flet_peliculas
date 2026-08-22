import flet as ft

from services.pelicula_service import obtener_todos

def crear_contenido_home(editar):
    peliculas = obtener_todos()

    filas = []

    for pelicula in peliculas:
        filas.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(pelicula.id))),
                    ft.DataCell(ft.Text(pelicula.titulo)),
                    ft.DataCell(ft.Text(pelicula.director)),
                    ft.DataCell(ft.Text(str(pelicula.puntuacion))),
                    ft.DataCell(ft.IconButton(
                            icon=ft.Icons.EDIT,
                            tooltip="Editar",
                            on_click=lambda e, id_pelicula=pelicula.id: editar(id_pelicula),
                        )
                    ),
                ]
            )
        )

    tabla = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Título")),
            ft.DataColumn(ft.Text("Director")),
            ft.DataColumn(ft.Text("Puntuación")),
            ft.DataColumn(ft.Text("Acciones")),
        ],
        rows=filas,
    )

    return ft.Column(
        controls=[
            ft.Icon(ft.Icons.MOVIE,size=70),
            ft.Text(
                "Listado de Películas",
                size=30,
                weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Text(
                "Películas registradas en el sistema",
                size=18,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(
                content=tabla,
                alignment=ft.Alignment.CENTER,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        expand=True,
        scroll=ft.ScrollMode.AUTO,
    )

def mostrar_home(contenedor, editar):
    contenedor.content = crear_contenido_home(editar)
