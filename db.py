#----------------------------------------SEBASTIAN MAMANI-------------------------
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def obtenerConexion():
    """Establece y retorna la conexión a la base de datos MySQL."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "objetos_perdidos_db")
    )


def verificarUsuario(nombreUsuario, claveAcceso):
    """Verifica las credenciales del usuario en la tabla propietario."""
    conexion = None
    try:
        conexion = obtenerConexion()
        cursor = conexion.cursor(dictionary=True)
        consultaSql = "SELECT * FROM propietario WHERE correo = %s AND telefono = %s;"
        cursor.execute(consultaSql, (nombreUsuario, claveAcceso))
        usuarioEncontrado = cursor.fetchone()
        cursor.close()
        return usuarioEncontrado
    except Exception as errorConexion:
        print(f"Error al verificar usuario: {errorConexion}")
        return None
    finally:
        if conexion and conexion.is_connected():
            conexion.close()


#----------------------------------------EVER-------------------------



#----------------------------------------JAFET-------------------------




#-----------------------------SEBAS ORIHUELA-------------------------



#----------------------------------------NOEMI-------------------------



