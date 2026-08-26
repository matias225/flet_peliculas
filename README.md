## 1. Instalar las dependencias
```bash
pip install -r requirements.txt
```
## 2. Renombrar .env_template a .env y completar datos
```dotenv
DATABASE_URL=mysql+pymysql://usuario:contraseña@localhost:port/nombre_base_datos
DEBUG=true
FLET_MODO=escritorio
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

## 8. Modo de ejecución en desarrollo

La app soporta dos modos, controlados por la variable `FLET_MODO` en el `.env`:

- `FLET_MODO=web` → abre en el navegador (http://localhost:8550), accesible también desde otros dispositivos de la red local.
- `FLET_MODO=escritorio` → abre como ventana nativa de escritorio.

Para cambiar de modo, editá esa línea en el `.env` y volvé a correr:
```bash
python app.py
```
## 9. Empaquetar como ejecutable (.exe)
```bash
pip install pyinstaller
flet pack app.py --hidden-import pymysql
```
El ejecutable queda en `dist\app.exe`. Siempre corre en modo escritorio nativo, sin importar el valor de `FLET_MODO`.

**Importante:** el `.exe` necesita su propio archivo `.env` al lado, en la misma carpeta (`dist\.env`), con las credenciales de conexión a MySQL. No se empaqueta dentro del ejecutable por seguridad, así que hay que copiarlo manualmente cada vez que se genera una nueva build:
```bash
copy .env dist.env
```
Si compartís el `.exe` con otra persona o lo movés de carpeta, recordá copiar el `.env` junto con él (o crear uno nuevo con sus propios datos de conexión).