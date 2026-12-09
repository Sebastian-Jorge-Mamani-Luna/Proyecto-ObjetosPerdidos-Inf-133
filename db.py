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


def obtenerObjetos():
    """Obtiene la lista completa de objetos registrados formateando fechas."""
    conexion = None
    try:
        conexion = obtenerConexion()
        cursor = conexion.cursor(dictionary=True)
        consultaSql = """
            SELECT r.id_objeto, r.descripcion, r.categoria, r.tipo_reporte,
                   DATE_FORMAT(r.fecha_registro, '%Y-%m-%d') AS fecha_registro,
                   r.estado, r.solicitud_recuperacion,
                   DATE_FORMAT(r.fecha_solicitud, '%Y-%m-%d') AS fecha_solicitud,
                   CONCAT(p.nombre, ' ', p.apellido) AS propietario,
                   u.nombre_lugar
            FROM registro_objeto r
            INNER JOIN propietario p ON r.id_propietario = p.id_propietario
            INNER JOIN ubicacion u ON r.id_ubicacion = u.id_ubicacion
            ORDER BY r.fecha_registro DESC;
        """
        cursor.execute(consultaSql)
        listaObjetos = cursor.fetchall()
        cursor.close()
        return listaObjetos
    except Exception as errorConsulta:
        print(f"Error al obtener objetos: {errorConsulta}")
        return []
    finally:
        if conexion and conexion.is_connected():
            conexion.close()


def actualizarEstadoObjeto(idObjeto, nuevoEstado):
    """Requisito 4: Actualiza el estado del objeto."""
    conexion = None
    try:
        conexion = obtenerConexion()
        cursor = conexion.cursor()
        consultaSql = "UPDATE registro_objeto SET estado = %s WHERE id_objeto = %s;"
        cursor.execute(consultaSql, (nuevoEstado, idObjeto))
        conexion.commit()
        cursor.close()
        return True
    except Exception as errorActualizar:
        print(f"Error al actualizar estado: {errorActualizar}")
        if conexion:
            conexion.rollback()
        return False
    finally:
        if conexion and conexion.is_connected():
            conexion.close()


def eliminarObjeto(idObjeto):
    """Elimina un objeto registrado por su idObjeto."""
    conexion = None
    try:
        conexion = obtenerConexion()
        cursor = conexion.cursor()
        consultaSql = "DELETE FROM registro_objeto WHERE id_objeto = %s;"
        cursor.execute(consultaSql, (idObjeto,))
        conexion.commit()
        cursor.close()
        return True
    except Exception as errorEliminar:
        print(f"Error al eliminar objeto: {errorEliminar}")
        if conexion:
            conexion.rollback()
        return False
    finally:
        if conexion and conexion.is_connected():
            conexion.close()



#----------------------------------------JAFET-------------------------
def crearObjetoExtraviado(descripcion, categoria, tipoReporte, fechaRegistro, estado, solicitudRecuperacion, fechaSolicitud, idPropietario, idUbicacion):
    conexion = none
    try:
        conexion = obtenerConexion()
        cursor = conexion.cursor()
        consultaSql = """INSERT INTO registro_objeto (
                descripcion, categoria, tipo_reporte, fecha_registro,
                estado, solicitud_recuperacion, fecha_solicitud, id_propietario, id_ubicacion
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s);"""
        cursor.execute(consultaSql, (
            descripcion, categoria, tipoReporte, fechaRegistro,
            estado, solicitudRecuperacion, fechaSolicitud, idPropietario, idUbicacion
        ))
        conexion.commit()
        cursor.close()
        return True
    except Exception as errorInsertar:
        print(f"Error al registrar objeto: {errorInsertar}")
        if conexion:
            conexion.rollback()
        return False
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

#-----------------------------SEBAS ORIHUELA-------------------------

def filtrarObjetos(categoria, fechaRegistro, nombreLugar):
    """Requisito 2: Filtra objetos por categoría, fecha o ubicación."""
    conexion = None
    try:
        conexion = obtenerConexion()
        cursor = conexion.cursor(dictionary=True)
        consultaSql = """
            SELECT r.id_objeto, r.descripcion, r.categoria, r.tipo_reporte,
                   DATE_FORMAT(r.fecha_registro, '%Y-%m-%d') AS fecha_registro, 
                   r.estado, u.nombre_lugar AS ubicacion
            FROM registro_objeto r
            INNER JOIN ubicacion u ON r.id_ubicacion = u.id_ubicacion
            WHERE 1=1
        """
        parametros = []
        if categoria:
            consultaSql += " AND r.categoria = %s"
            parametros.append(categoria)
        if fechaRegistro:
            consultaSql += " AND r.fecha_registro = %s"
            parametros.append(fechaRegistro)
        if nombreLugar:
            consultaSql += " AND u.nombre_lugar = %s"
            parametros.append(nombreLugar)

        cursor.execute(consultaSql, tuple(parametros))
        listaFiltrada = cursor.fetchall()
        cursor.close()
        return listaFiltrada
    except Exception as errorFiltro:
        print(f"Error al filtrar objetos: {errorFiltro}")
        return []
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

#----------------------------------------NOEMI-------------------------
def obtenerEstadisticasReportes():
    """Requisito 5: Obtiene totales, recuperados vs pendientes y reporte agrupado por lugar."""
    conexion = None
    try:
        conexion = obtenerConexion()
        cursor = conexion.cursor(dictionary=True)
        
        cursor.execute("SELECT COUNT(*) AS totalRegistros FROM registro_objeto;")
        resTotal = cursor.fetchone()
        total = resTotal["totalRegistros"] if resTotal and resTotal["totalRegistros"] is not None else 0
        
        cursor.execute("SELECT COUNT(*) AS totalRecuperados FROM registro_objeto WHERE estado = 'entregado';")
        resRec = cursor.fetchone()
        recuperados = resRec["totalRecuperados"] if resRec and resRec["totalRecuperados"] is not None else 0
        
        cursor.execute("SELECT COUNT(*) AS totalPendientes FROM registro_objeto WHERE estado <> 'entregado';")
        resPen = cursor.fetchone()
        pendientes = resPen["totalPendientes"] if resPen and resPen["totalPendientes"] is not None else 0
        
        cursor.execute("SELECT COUNT(*) AS totalExtraviados FROM registro_objeto WHERE tipo_reporte = 'extraviado';")
        resExt = cursor.fetchone()
        extraviados = resExt["totalExtraviados"] if resExt and resExt["totalExtraviados"] is not None else 0

        # Consulta SQL Requisito 5 Combinado 
        consultaLugares = """
            SELECT u.nombre_lugar AS ubicacion,
                   COUNT(r.id_objeto) AS totalReportes,
                   (SELECT COUNT(*) FROM registro_objeto r2 WHERE r2.id_ubicacion = u.id_ubicacion AND r2.estado = 'entregado') AS recuperados,
                   (SELECT COUNT(*) FROM registro_objeto r3 WHERE r3.id_ubicacion = u.id_ubicacion AND r3.estado <> 'entregado') AS pendientes
            FROM ubicacion u
            LEFT JOIN registro_objeto r ON u.id_ubicacion = r.id_ubicacion
            GROUP BY u.id_ubicacion, u.nombre_lugar
            ORDER BY totalReportes DESC;
        """
        cursor.execute(consultaLugares)
        lugaresConMasReportes = cursor.fetchall()
        cursor.close()

        return {
            "totalRegistros": total,
            "totalRecuperados": recuperados,
            "totalPendientes": pendientes,
            "totalExtraviados": extraviados,
            "lugares": lugaresConMasReportes
        }
    except Exception as errorReporte:
        print(f"Error al generar estadísticas SQL: {errorReporte}")
        return {
            "totalRegistros": 0,
            "totalRecuperados": 0,
            "totalPendientes": 0,
            "totalExtraviados": 0,
            "lugares": []
        }
    finally:
        if conexion and conexion.is_connected():
            conexion.close()
