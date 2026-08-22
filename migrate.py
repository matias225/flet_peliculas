import subprocess
from dotenv import load_dotenv

load_dotenv()

def ejecutar_comando(comando):
    print(f"\n🚀 Ejecutando: {' '.join(comando)}")

    resultado = subprocess.run(comando, capture_output=True, text=True,)

    if resultado.stdout:
        print(resultado.stdout)

    if resultado.stderr:
        print(resultado.stderr)

    if resultado.returncode != 0:
        raise RuntimeError(f"El comando falló con código {resultado.returncode}")

def main():
    try:
        print("========================================")
        print("🎬 MIGRACIÓN FLET PELÍCULAS")
        print("========================================")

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
