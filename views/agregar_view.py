import flet as ft

from services.pelicula_service import actualizar_pelicula, crear_pelicula

def mostrar_agregar(page, contenedor, volver, pelicula=None):
    modo_editar = pelicula is not None

    titulo = ft.TextField(
        label="Título",
        hint_text="Ingresá el título de la película",
        width=400,
        value=pelicula.titulo if modo_editar else "",
    )

    director = ft.TextField(
        label="Director",
        hint_text="Ingresá el director",
        width=400,
        value=pelicula.director if modo_editar else "",
    )

    puntuacion = ft.TextField(
        label="Puntuación",
        hint_text="Ingresá una puntuación del 1 al 10",
        width=400,
        keyboard_type=ft.KeyboardType.NUMBER,
        value=str(pelicula.puntuacion) if modo_editar else "",
    )

    mensaje = ft.Text(size=16)

    def guardar(e):
        if not titulo.value.strip():
            mensaje.value = "⚠️ El título es obligatorio."
            page.update()
            return

        if not director.value.strip():
            mensaje.value = "⚠️ El director es obligatorio."
            page.update()
            return

        if not puntuacion.value.strip():
            mensaje.value = "⚠️ La puntuación es obligatoria."
            page.update()
            return

        try:
            puntuacion_numero = int(puntuacion.value)
        except ValueError:
            mensaje.value = "⚠️ La puntuación debe ser un número entero."
            page.update()
            return

        if puntuacion_numero < 1 or puntuacion_numero > 10:
            mensaje.value = "⚠️ La puntuación debe estar entre 1 y 10."
            page.update()
            return

        if modo_editar:
            actualizar_pelicula(
                pelicula.id,
                titulo.value.strip(),
                director.value.strip(),
                puntuacion_numero,
            )
        else:
            crear_pelicula(
                titulo.value.strip(),
                director.value.strip(),
                puntuacion_numero,
            )

        volver()

    def cancelar(e):
        volver()

    botones = ft.Row(
        controls=[
            ft.ElevatedButton(
                "Guardar cambios" if modo_editar else "Guardar",
                icon=ft.Icons.SAVE,
                on_click=guardar,
            ),
            ft.OutlinedButton(
                "Cancelar",
                icon=ft.Icons.CANCEL,
                on_click=cancelar,
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    formulario = ft.Column(
        controls=[
            ft.Icon(
                ft.Icons.EDIT if modo_editar else ft.Icons.MOVIE,
                size=70,
            ),
            ft.Text(
                "Editar Película" if modo_editar else "Agregar Película",
                size=30,
                weight=ft.FontWeight.BOLD,
            ),
            titulo,
            director,
            puntuacion,
            botones,
            mensaje,
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        expand=True,
        scroll=ft.ScrollMode.AUTO,
    )

    contenedor.content = formulario
