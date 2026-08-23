from sqlalchemy import select

from database import Session
from models.pelicula import Pelicula
from utils.resultado import Resultado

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

def obtener_todos():
    try:
        with Session() as session:
            peliculas = session.scalars(select(Pelicula).order_by(Pelicula.id)).all()

            return Resultado(True, datos=peliculas)

    except Exception:
        return Resultado(False, ERROR_CARGAR_PELICULAS)

def buscar_por_titulo(texto):
    try:
        with Session() as session:
            peliculas = session.scalars(
                select(Pelicula)
                .where(Pelicula.titulo.ilike(f"%{texto}%"))
                .order_by(Pelicula.id)
            ).all()

            return Resultado(
                True,
                datos=peliculas,
            )

    except Exception:
        return Resultado(
            False,
            ERROR_BUSCAR_PELICULAS,
        )

def obtener_por_id(id_pelicula):
    try:
        with Session() as session:
            pelicula = session.get(Pelicula, id_pelicula)

            if pelicula is None:
                return Resultado(
                    False,
                    ERROR_PELICULA_NO_ENCONTRADA
                )

            return Resultado(True, datos=pelicula)

    except Exception:
        return Resultado(
            False,
            ERROR_OBTENER_PELICULA,
        )

def crear_pelicula(titulo, director, puntuacion):
    try:
        with Session() as session:
            pelicula = Pelicula(
                titulo=titulo,
                director=director,
                puntuacion=puntuacion,
            )

            session.add(pelicula)
            session.commit()

            return Resultado(
                True,
                EXITO_GUARDAR_PELICULA,
                pelicula,
            )

    except Exception:
        return Resultado(
            False,
            ERROR_GUARDAR_PELICULA,
        )


def actualizar_pelicula(id_pelicula, titulo, director, puntuacion):
    try:
        with Session() as session:
            pelicula = session.get(Pelicula, id_pelicula)

            if pelicula is None:
                return Resultado(
                    False,
                    ERROR_PELICULA_NO_ENCONTRADA,
                )

            pelicula.titulo = titulo
            pelicula.director = director
            pelicula.puntuacion = puntuacion

            session.commit()

            return Resultado(
                True,
                EXITO_ACTUALIZAR_PELICULA,
                pelicula,
            )

    except Exception:
        return Resultado(
            False,
            ERROR_ACTUALIZAR_PELICULA,
        )

def eliminar_pelicula(id_pelicula):
    try:
        with Session() as session:
            pelicula = session.get(Pelicula, id_pelicula)

            if pelicula is None:
                return Resultado(
                    False,
                    ERROR_PELICULA_NO_ENCONTRADA,
                )

            session.delete(pelicula)
            session.commit()

            return Resultado(
                True,
                EXITO_ELIMINAR_PELICULA,
            )

    except Exception:
        return Resultado(
            False,
            ERROR_ELIMINAR_PELICULA,
        )
