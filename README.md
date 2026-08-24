## 1. Instalar las dependencias
```bash
pip install -r requirements.txt
```
## 2. Renombrar .env_template a .env y completar datos
```dotenv
DATABASE_URL=mysql+pymysql://usuario:contraseña@localhost:port/nombre_base_datos
DEBUG=true
```
## 3. Crear la base de datos en MySQL

```sql
CREATE DATABASE flet_peliculas_db;
```
## 4. Probar la conexión con la base de datos
```bash
python database.py
```
## 5. Crear la tabla con alembic
```bash
alembic upgrade head
```
## 6. Insertar valores de prueba
```sql
USE flet_peliculas_db;
INSERT INTO peliculas (titulo, director, puntuacion) 
VALUES ('Matrix', 'Lana y Lilly Wachowski', 9), 
('Inception', 'Christopher Nolan', 9), 
('Jurassic Park', 'Steven Spielberg', 8);
```
Verificarlos con: 
```sql 
SELECT * FROM peliculas;
```
## 7. Correr la aplicación
```bash
flet app.py
```
o
```bash
python app.py
```
