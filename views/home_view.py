import flet as ft

from services.pelicula_service import (
    buscar_por_titulo,
    obtener_todos,
)
from utils.mensajes import MENSAJE_SIN_RESULTADOS

def crear_contenido_home(
    page,
    editar,
    eliminar,
    actualizar,
):
    resultado = obtener_todos()

    if not resultado.exito:
        return crear_error_conexion(
            resultado.mensaje,
            actualizar,
        )

    return crear_interfaz(
        page,
        resultado.datos,
        editar,
        eliminar,
        actualizar,
    )


def crear_error_conexion(
    mensaje,
    actualizar,
):
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Icon(
                    ft.Icons.ERROR_OUTLINE,
                    size=60,
                ),
                ft.Text(
                    mensaje,
                    size=20,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "Verificá la conexión con la base de datos.",
                    size=16,
                ),
                ft.Button(
                    "Reintentar",
                    icon=ft.Icons.REFRESH,
                    on_click=actualizar,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        alignment=ft.Alignment.CENTER,
        expand=True,
    )


def crear_interfaz(
    page,
    peliculas,
    editar,
    eliminar,
    actualizar,
):
    def ejecutar_busqueda(e):
        texto = campo_busqueda.value.strip()

        if texto:
            resultado = buscar_por_titulo(
                texto
            )
        else:
            resultado = obtener_todos()

        if not resultado.exito:
            contenedor_tabla.content = crear_error_conexion(
                resultado.mensaje,
                actualizar,
            )
        else:
            contenedor_tabla.content = crear_tabla(
                resultado.datos,
                editar,
                eliminar,
            )

        page.update()

    def limpiar_busqueda(e):
        campo_busqueda.value = ""

        resultado = obtener_todos()

        if not resultado.exito:
            contenedor_tabla.content = crear_error_conexion(
                resultado.mensaje,
                actualizar,
            )
        else:
            contenedor_tabla.content = crear_tabla(
                resultado.datos,
                editar,
                eliminar,
            )

        page.update()

    campo_busqueda = ft.TextField(
        label="Buscar por título",
        hint_text="Ingresá el título...",
        prefix_icon=ft.Icons.SEARCH,
        width=400,
        on_submit=ejecutar_busqueda,
    )

    boton_buscar = ft.Button(
        "Buscar",
        icon=ft.Icons.SEARCH,
        on_click=ejecutar_busqueda,
    )

    boton_limpiar = ft.OutlinedButton(
        "Limpiar",
        icon=ft.Icons.CLEAR,
        on_click=limpiar_busqueda,
    )

    contenedor_tabla = ft.Container(
        content=crear_tabla(
            peliculas,
            editar,
            eliminar,
        ),
        alignment=ft.Alignment.CENTER,
        expand=True,
    )

    boton_actualizar = ft.Button(
        "Actualizar",
        icon=ft.Icons.REFRESH,
        on_click=actualizar,
    )

    encabezado = ft.Row(
        controls=[
            ft.Text(
                "Listado de Películas",
                size=30,
                weight=ft.FontWeight.BOLD,
            ),
            boton_actualizar,
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    buscador = ft.Row(
        controls=[
            campo_busqueda,
            boton_buscar,
            boton_limpiar,
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    return ft.Column(
        controls=[
            ft.Icon(
                ft.Icons.MOVIE,
                size=70,
            ),
            encabezado,
            ft.Text(
                "Películas registradas en el sistema",
                size=18,
                text_align=ft.TextAlign.CENTER,
            ),
            buscador,
            contenedor_tabla,
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        expand=True,
        scroll=ft.ScrollMode.AUTO,
    )


def crear_tabla(
    peliculas,
    editar,
    eliminar,
):
    if not peliculas:
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(
                        ft.Icons.SEARCH_OFF,
                        size=60,
                    ),
                    ft.Text(
                        MENSAJE_SIN_RESULTADOS,
                        size=20,
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            alignment=ft.Alignment.CENTER,
            expand=True,
        )

    filas = []

    for pelicula in peliculas:
        acciones = ft.Row(
            controls=[
                ft.IconButton(
                    icon=ft.Icons.EDIT,
                    tooltip="Editar",
                    on_click=lambda e, id_pelicula=pelicula.id: editar(
                        id_pelicula
                    ),
                ),
                ft.IconButton(
                    icon=ft.Icons.DELETE,
                    tooltip="Eliminar",
                    on_click=lambda e, id_pelicula=pelicula.id: eliminar(
                        id_pelicula
                    ),
                ),
            ],
        )

        filas.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(
                        ft.Text(
                            str(pelicula.id)
                        )
                    ),
                    ft.DataCell(
                        ft.Text(
                            pelicula.titulo
                        )
                    ),
                    ft.DataCell(
                        ft.Text(
                            pelicula.director
                        )
                    ),
                    ft.DataCell(
                        ft.Text(
                            str(pelicula.puntuacion)
                        )
                    ),
                    ft.DataCell(
                        acciones
                    ),
                ]
            )
        )

    tabla = ft.DataTable(
        columns=[
            ft.DataColumn(
                ft.Text("ID")
            ),
            ft.DataColumn(
                ft.Text("Título")
            ),
            ft.DataColumn(
                ft.Text("Director")
            ),
            ft.DataColumn(
                ft.Text("Puntuación")
            ),
            ft.DataColumn(
                ft.Text("Acciones")
            ),
        ],
        rows=filas,
    )

    return ft.Row(
        controls=[
            tabla,
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
    )


def mostrar_home(
    page,
    contenedor,
    editar,
    eliminar,
    actualizar,
):
    contenedor.content = crear_contenido_home(
        page,
        editar,
        eliminar,
        actualizar,
    )
