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
        hint_text="Ingresá un número del 1 al 10",
        width=400,
        keyboard_type=ft.KeyboardType.NUMBER,
        value=str(pelicula.puntuacion) if modo_editar else "",
    )

    # Texto para mostrar errores de validación en el propio formulario
    mensaje_error = ft.Text(
        "",
        visible=False,
        size=14,
        weight=ft.FontWeight.BOLD,
    )

    boton_guardar = ft.Button(
        "Guardar cambios" if modo_editar else "Guardar",
        icon=ft.Icons.SAVE,
        disabled=True,
    )

    def limpiar_error():
        mensaje_error.value = ""
        mensaje_error.visible = False

    def mostrar_error(texto):
        mensaje_error.value = f"⚠ {texto}"
        mensaje_error.visible = True
        page.update()

    def validar_datos():
        titulo_valido = bool(titulo.value.strip())
        director_valido = bool(director.value.strip())

        puntuacion_valida = False
        try:
            valor = int(puntuacion.value.strip())
            puntuacion_valida = 1 <= valor <= 10
        except ValueError:
            puntuacion_valida = False

        return titulo_valido and director_valido and puntuacion_valida

    def cambio_campo(e):
        # Cada vez que el usuario toca un campo:
        # 1) se limpia el error viejo (si había)
        # 2) se recalcula si el botón Guardar debe estar habilitado
        #    (solo mira que los campos NO estén vacíos, no valida rangos)
        limpiar_error()

        completo = (
            titulo.value.strip()
            and director.value.strip()
            and puntuacion.value.strip()
        )

        boton_guardar.disabled = not completo
        page.update()

    titulo.on_change = cambio_campo
    director.on_change = cambio_campo
    puntuacion.on_change = cambio_campo

    def guardar(e):
        if not validar_datos():
            mostrar_error("Completá correctamente todos los campos.")
            return

        boton_guardar.disabled = True
        limpiar_error()
        page.update()

        try:
            puntuacion_numero = int(puntuacion.value.strip())
        except ValueError:
            mostrar_error("La puntuación debe ser un número.")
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

        if not resultado.exito:
            mostrar_error(resultado.mensaje)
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
            ft.Icon(
                ft.Icons.EDIT if modo_editar else ft.Icons.MOVIE,
                size=70,
            ),
            ft.Text(
                "Editar Película" if modo_editar else "Agregar Película",
                size=30,
                weight=ft.FontWeight.BOLD,
            ),
            ft.Text(
                "Modificá los datos de la película."
                if modo_editar
                else "Completá los datos para registrar una película.",
                size=16,
            ),
            titulo,
            director,
            puntuacion,
            mensaje_error,
            botones,
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        expand=True,
        scroll=ft.ScrollMode.AUTO,
    )

    contenedor.content = formulario

    # Estado inicial: botón deshabilitado si falta algún campo
    boton_guardar.disabled = not (
        titulo.value.strip() and director.value.strip() and puntuacion.value.strip()
    )
    page.update()