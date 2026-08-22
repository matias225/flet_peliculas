## 1. Instalar las dependencias

`pip install -r requirements.txt`

## 2. Renombrar .env_template a .env y completar datos

## 3. Crear la base de datos en MySQL

`CREATE DATABASE flet_peliculas_db;`

## 4. Probar la conexión con la base de datos

`python database.py`

## 5. Crear la tabla con alembic

`alembic upgrade head`

## 6. Insertar valores de prueba

`USE flet_peliculas_db;`

`INSERT INTO peliculas (titulo, director, puntuacion) VALUES ('Matrix', 'Lana y Lilly Wachowski', 9), ('Inception', 'Christopher Nolan', 9), ('Jurassic Park', 'Steven Spielberg', 8);`

Verificarlos con: `SELECT * FROM peliculas;`

## 7. Correr la aplicación

`python app.py` o `flet app.py`
