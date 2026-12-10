# Guía de Instalación y Ejecución - INF-133

## Requisitos
- Python 3.10 o superior
- MySQL / MariaDB (XAMPP)

## Pasos para Ejecutar

1. Crear y activar el entorno virtual:
   - Windows: `python -m venv env` y luego `.\env\Scripts\activate`

2. Instalar dependencias:
   `pip install -r requirements.txt`

3. Base de Datos:
   Importar el archivo `backup.sql` en phpMyAdmin.

4. Variables de Entorno (.env):
   Crear el archivo `.env` con los datos de conexión a MySQL.

5. Iniciar el servidor:
   `python app.py`


