from sqlalchemy import select

from database import Session
from models.pelicula import Pelicula

from utils.mensajes import (
    ERROR_ACTUALIZAR_PELICULA,
    ERROR_BUSCAR_PELICULAS,
    ERROR_CARGAR_PELICULAS,
    ERROR_ELIMINAR_PELICULA,
    ERROR_GUARDAR_PELICULA,
    ERROR_OBTENER_PELICULA,
    ERROR_PELICULA_NO_ENCONTRADA,
    EXITO_ACTUALIZAR_PELICULA,
    EXITO_ELIMINAR_PELICULA,
    EXITO_GUARDAR_PELICULA,
)

from utils.resultado import Resultado
from utils.validaciones import validar_pelicula

def obtener_todos():
    try:
        with Session() as session:
            peliculas = session.scalars(select(Pelicula).order_by(Pelicula.id)).all()
            return Resultado.exito_resultado(datos=peliculas)

    except Exception:
        return Resultado.error(ERROR_CARGAR_PELICULAS)

def buscar_por_titulo(texto):
    try:
        with Session() as session:
            peliculas = session.scalars(select(Pelicula)
                .where(Pelicula.titulo.ilike(f"%{texto}%"))
                .order_by(Pelicula.id)).all()

            return Resultado.exito_resultado(datos=peliculas)

    except Exception:
        return Resultado.error(ERROR_BUSCAR_PELICULAS)

def obtener_por_id(id_pelicula):
    try:
        with Session() as session:
            pelicula = session.get(Pelicula, id_pelicula)

            if pelicula is None:
                return Resultado.error(ERROR_PELICULA_NO_ENCONTRADA)

            return Resultado.exito_resultado(datos=pelicula)

    except Exception:
        return Resultado.error(ERROR_OBTENER_PELICULA)

def crear_pelicula(titulo, director, puntuacion):

    error = validar_pelicula(titulo, director, puntuacion)

    if error:
        return Resultado.error(error)

    with Session() as session:
        try:
            pelicula = Pelicula(
                titulo=titulo.strip(),
                director=director.strip(),
                puntuacion=int(puntuacion),
            )

            session.add(pelicula)
            session.commit()

            return Resultado.exito_resultado(EXITO_GUARDAR_PELICULA, pelicula)

        except Exception:
            session.rollback()
            return Resultado.error(ERROR_GUARDAR_PELICULA)

def actualizar_pelicula(id_pelicula, titulo, director, puntuacion):

    error = validar_pelicula(titulo, director, puntuacion)

    if error:
        return Resultado.error(error)

    with Session() as session:
        try:
            pelicula = session.get(Pelicula, id_pelicula)

            if pelicula is None:
                return Resultado.error(ERROR_PELICULA_NO_ENCONTRADA)

            pelicula.titulo = titulo.strip()
            pelicula.director = director.strip()
            pelicula.puntuacion = int(puntuacion)

            session.commit()

            return Resultado.exito_resultado(EXITO_ACTUALIZAR_PELICULA, pelicula)

        except Exception:
            session.rollback()
            return Resultado.error(ERROR_ACTUALIZAR_PELICULA)

def eliminar_pelicula(id_pelicula):
    with Session() as session:
        try:
            pelicula = session.get(Pelicula, id_pelicula)

            if pelicula is None:
                return Resultado.error(ERROR_PELICULA_NO_ENCONTRADA)

            session.delete(pelicula)
            session.commit()

            return Resultado.exito_resultado(EXITO_ELIMINAR_PELICULA)

        except Exception:
            session.rollback()
            return Resultado.error(ERROR_ELIMINAR_PELICULA)
