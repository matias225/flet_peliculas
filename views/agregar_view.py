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

    boton_guardar = ft.Button(
        "Guardar cambios" if modo_editar else "Guardar",
        icon=ft.Icons.SAVE, disabled=True,
    )

    def validar_formulario(e=None):
        titulo_valido = bool(titulo.value.strip())
        director_valido = bool(director.value.strip())

        puntuacion_valida = False

        if puntuacion.value.strip():
            try:
                puntuacion_numero = int(puntuacion.value)

                if 1 <= puntuacion_numero <= 10:
                    puntuacion_valida = True
            except ValueError:
                puntuacion_valida = False

        boton_guardar.disabled = not (
            titulo_valido
            and director_valido
            and puntuacion_valida
        )

        if e is not None:
            page.update()

    titulo.on_change = validar_formulario
    director.on_change = validar_formulario
    puntuacion.on_change = validar_formulario

    def guardar(e):
        boton_guardar.disabled = True
        mensaje.value = "Guardando..."
        page.update()

        if not titulo.value.strip():
            mensaje.value = "⚠️ El título es obligatorio."
            boton_guardar.disabled = False
            page.update()
            return

        if not director.value.strip():
            mensaje.value = "⚠️ El director es obligatorio."
            boton_guardar.disabled = False
            page.update()
            return

        if not puntuacion.value.strip():
            mensaje.value = "⚠️ La puntuación es obligatoria."
            boton_guardar.disabled = False
            page.update()
            return

        try:
            puntuacion_numero = int(puntuacion.value)
        except ValueError:
            mensaje.value = "⚠️ La puntuación debe ser un número entero."
            boton_guardar.disabled = False
            page.update()
            return

        if puntuacion_numero < 1 or puntuacion_numero > 10:
            mensaje.value = "⚠️ La puntuación debe estar entre 1 y 10."
            boton_guardar.disabled = False
            page.update()
            return

        if modo_editar:
            resultado = actualizar_pelicula(
                pelicula.id,
                titulo.value.strip(),
                director.value.strip(),
                puntuacion_numero,
            )
        else:
            resultado = crear_pelicula(
                titulo.value.strip(),
                director.value.strip(),
                puntuacion_numero,
            )

        if resultado is None:
            mensaje.value = "❌ No se pudo guardar la película."
            boton_guardar.disabled = False
            page.update()
            return

        if modo_editar:
            volver("Película actualizada correctamente.")
        else:
            volver("Película guardada correctamente.")

    boton_guardar.on_click = guardar

    def cancelar(e):
        volver()

    boton_cancelar = ft.OutlinedButton(
        "Cancelar",
        icon=ft.Icons.CANCEL,
        on_click=cancelar,
    )

    botones = ft.Row(
        controls=[boton_guardar, boton_cancelar],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    formulario = ft.Column(
        controls=[
            ft.Icon(ft.Icons.EDIT if modo_editar else ft.Icons.MOVIE, size=70),
            ft.Text(
                "Editar Película" if modo_editar else "Agregar Película",
                size=30, weight=ft.FontWeight.BOLD,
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

    validar_formulario()
