import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

if not DATABASE_URL:
    raise RuntimeError("No se encontró la variable DATABASE_URL.")
