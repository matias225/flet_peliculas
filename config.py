import os
import sys
from pathlib import Path

from dotenv import load_dotenv

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent


ENV_FILE = BASE_DIR / ".env"

with open(os.path.join(BASE_DIR, "debug_ruta.txt"), "w") as f:
    f.write(f"directorio_base: {BASE_DIR}\n")
    f.write(f"ruta_env: {ENV_FILE}\n")
    f.write(f"existe el .env ahi?: {os.path.exists(ENV_FILE)}\n")

load_dotenv(
    ENV_FILE
)


DATABASE_URL = os.getenv(
    "DATABASE_URL"
)

DEBUG = os.getenv(
    "DEBUG",
    "false",
).lower() == "true"


if not DATABASE_URL:
    raise RuntimeError(
        "No se encontró la variable DATABASE_URL."
    )