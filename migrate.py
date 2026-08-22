import os
import subprocess

from dotenv import load_dotenv
from sqlalchemy import create_engine, inspect, text

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASS}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

def ejecutar_comando(comando):
    print(f"\n🚀 Ejecutando: {' '.join(comando)}")

    resultado = subprocess.run(comando, capture_output=True, text=True,)

    if resultado.stdout:
        print(resultado.stdout)

    if resultado.stderr:
        print(resultado.stderr)

    if resultado.returncode != 0:
        raise RuntimeError(f"El comando falló con código {resultado.returncode}")

def verificar_alembic_version():
    engine = create_engine(DATABASE_URL)
    try:
        inspector = inspect(engine)
        tablas = inspector.get_table_names()

        if "alembic_version" in tablas:
            print("ℹ️ La tabla alembic_version existe.")
            with engine.begin() as connection:
                connection.execute(
                    text("DROP TABLE alembic_version")
                )
            print("🗑️ Tabla alembic_version eliminada.")

    finally:
        engine.dispose()

def main():
    try:
        print("========================================")
        print("🎬 MIGRACIÓN FLET PELÍCULAS")
        print("========================================")

        verificar_alembic_version()
        ejecutar_comando(["alembic", "revision", "--autogenerate", "-m", "crear peliculas"])
        ejecutar_comando(["alembic", "upgrade", "head"])

        print("\n========================================")
        print("✅ Migración completada correctamente")
        print("========================================")

    except Exception as e:
        print("\n❌ Error durante la migración:")
        print(e)

if __name__ == "__main__":
    main()
