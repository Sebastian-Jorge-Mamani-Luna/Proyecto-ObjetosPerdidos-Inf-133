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


@app.route('/api/objetos/<int:idObjeto>/estado', methods=['PUT'])
@jwt_required()
def apiActualizarEstado(idObjeto):
    """Actualiza el estado de un objeto en la BD."""
    datos = request.get_json()
    nuevoEstado = datos.get("estado")
    if not nuevoEstado:
        return jsonify({"mensaje": "Estado requerido"}), 400

    actualizado = db.actualizarEstadoObjeto(idObjeto, nuevoEstado)
    if actualizado:
        return jsonify({"mensaje": "Estado actualizado correctamente"}), 200
    return jsonify({"mensaje": "Error al actualizar estado"}), 500


@app.route('/api/objetos/<int:idObjeto>', methods=['DELETE'])
@jwt_required()
def apiEliminarObjeto(idObjeto):
    """Elimina un objeto especifico de la BD."""
    eliminado = db.eliminarObjeto(idObjeto)
    if eliminado:
        return jsonify({"mensaje": f"Objeto {idObjeto} eliminado correctamente"}), 200
    return jsonify({"mensaje": "No se pudo eliminar el objeto"}), 500



#-----------------------------SEBAS ORIHUELA-------------------------

@app.route('/api/objetos/buscar', methods=['GET'])
def apiBuscarObjetos():
    """Retorna los objetos filtrados según los parámetros recibidos."""
    categoria = request.args.get('categoria', '')
    fecha = request.args.get('fecha', '')
    ubicacion = request.args.get('ubicacion', '')
    
    resultados = db.filtrarObjetos(categoria, fecha, ubicacion)
    return jsonify(resultados), 200

#----------------------------------------JAFET-------------------------
@app.route('/api/objetos', methods=['POST'])
@jwt_required()
def apiCrearObjeto():
    """Registra un nuevo objeto extraviado o encontrado."""
    datos = request.get_json()
    if not datos:
        return jsonify({"mensaje": "Datos no proporcionados"}), 400

    creado = db.crearObjetoExtraviado(
        datos.get("descripcion"),
        datos.get("categoria"),
        datos.get("tipoReporte"),
        datos.get("fechaRegistro"),
        datos.get("estado", "reportado"),
        datos.get("solicitudRecuperacion", None),
        datos.get("fechaSolicitud", None),
        datos.get("idPropietario", 1),
        datos.get("idUbicacion", 1)
    )
    if creado:
        return jsonify({"mensaje": "Objeto registrado con éxito"}), 201
    return jsonify({"mensaje": "Error al registrar objeto"}), 500

#----------------------NOEMI SARAVIA-------------------------
# --- REPORTES Y ESTADÍSTICAS ---
@app.route('/api/reportes/estadisticas', methods=['GET'])
def apiObtenerEstadisticas():
    """Endpoint con totales y datos agregados para reportes."""
    estadisticas = db.obtenerEstadisticasReportes()
    return jsonify(estadisticas), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)



