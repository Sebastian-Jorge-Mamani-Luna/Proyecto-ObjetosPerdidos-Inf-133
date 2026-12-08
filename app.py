#----------------------------------------SEBASTIAN MAMANI-------------------------

from flask import Flask, request, jsonify, render_template
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import db

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "clave_secreta_super_segura_web3"
gestorJwt = JWTManager(app)

@app.route('/')
def vistaInicio():
    """Página 2: Lista principal de objetos con acciones."""
    listaObjetos = db.obtenerObjetos()
    return render_template('index.html', objetos=listaObjetos)

@app.route('/login')
def vistaLogin():
    """Página 1: Formulario de Login."""
    return render_template('login.html')

@app.route('/nuevo')
def vistaNuevo():
    """Página 3: Formulario para registrar nuevo objeto."""
    return render_template('nuevo_objeto.html')

@app.route('/reportes')
def vistaReportes():
    """Página 4: Dashboard de estadísticas y reportes."""
    return render_template('reportes.html')

@app.route('/buscar')
def vistaBuscar():
    """Página 5: Consulta interactiva con filtros."""
    return render_template('buscar.html')


@app.route('/api/login', methods=['POST'])
def apiLogin():
    """Autentica al usuario y genera el Token JWT."""
    datosEntrada = request.get_json()
    if not datosEntrada:
        return jsonify({"mensaje": "Datos no proporcionados"}), 400
        
    nombreUsuario = datosEntrada.get("nombreUsuario")
    claveAcceso = datosEntrada.get("claveAcceso")
    
    if nombreUsuario == "admin@unsa.bo" and claveAcceso == "123456":
        tokenAcceso = create_access_token(identity=nombreUsuario)
        return jsonify({"token": tokenAcceso, "mensaje": "Autenticación exitosa"}), 200
        
    usuarioValido = db.verificarUsuario(nombreUsuario, claveAcceso)
    if usuarioValido:
        tokenAcceso = create_access_token(identity=nombreUsuario)
        return jsonify({"token": tokenAcceso, "mensaje": "Autenticación exitosa"}), 200

    return jsonify({"mensaje": "Credenciales incorrectas"}), 401


#----------------------------------------EVER-------------------------



#-----------------------------SEBAS ORIHUELA-------------------------



#----------------------------------------JAFET-------------------------
def crearObjetoExtraviado(descripcion, categoria, tipoReporte, fechaRegistr, estado, solicitudRecuperacion, fechaSolicitud, idPropietario, idUbicacion):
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

#----------------------------------------NOEMI-------------------------



