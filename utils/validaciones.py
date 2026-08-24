def validar_pelicula(
    titulo,
    director,
    puntuacion,
):
    titulo = titulo.strip()
    director = director.strip()

    if not titulo:
        return "El título es obligatorio."

    if len(titulo) > 200:
        return "El título no puede superar los 200 caracteres."

    if not director:
        return "El director es obligatorio."

    if len(director) > 200:
        return "El director no puede superar los 200 caracteres."

    if puntuacion is None:
        return "La puntuación es obligatoria."

    try:
        puntuacion = float(puntuacion)
    except (TypeError, ValueError):
        return "La puntuación debe ser un número."

    if puntuacion < 0 or puntuacion > 10:
        return "La puntuación debe estar entre 0 y 10."

    return None
