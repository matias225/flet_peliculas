from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class Pelicula(Base):
    __tablename__ = "peliculas"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    titulo: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    director: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    puntuacion: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )


if __name__ == "__main__":
    pelicula = Pelicula(
        titulo="Matrix",
        director="Lana y Lilly Wachowski",
        puntuacion=9,
    )

    print("✅ Modelo creado correctamente")
    print(f"Título: {pelicula.titulo}")
    print(f"Director: {pelicula.director}")
    print(f"Puntuación: {pelicula.puntuacion}")
