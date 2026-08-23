from sqlalchemy import select

from database import Session
from models.pelicula import Pelicula

def obtener_todos():
    with Session() as session:
        peliculas = session.scalars(select(Pelicula).order_by(Pelicula.id)).all()

        return peliculas

def buscar_por_titulo(texto):
    with Session() as session:
        peliculas = session.scalars(
            select(Pelicula)
            .where(Pelicula.titulo.ilike(f"%{texto}%"))
            .order_by(Pelicula.id)
        ).all()

        return peliculas

def obtener_por_id(id_pelicula):
    with Session() as session:
        return session.get(Pelicula, id_pelicula)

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

            return pelicula

    except Exception:
        return None

def actualizar_pelicula(id_pelicula, titulo, director, puntuacion):
    try:
        with Session() as session:
            pelicula = session.get(Pelicula, id_pelicula)

            if pelicula is None:
                return None

            pelicula.titulo = titulo
            pelicula.director = director
            pelicula.puntuacion = puntuacion

            session.commit()

            return pelicula
    except Exception:
        return None

def eliminar_pelicula(id_pelicula):
    try:
        with Session() as session:
            pelicula = session.get(Pelicula, id_pelicula)

            if pelicula is None:
                return False

            session.delete(pelicula)
            session.commit()

            return True

    except Exception:
        return None
