function actualizarEstadoObjeto(idObjeto) {
    var token = localStorage.getItem("tokenJwt");

    if (!token) {
        alert("⚠️ ACCESO DENEGADO: Debes iniciar sesión con JWT para actualizar el estado.");
        window.location.href = "/login";
        return;
    }

    var selectElem = document.getElementById("selectEstado_" + idObjeto);
    var nuevoEstado = selectElem ? selectElem.value : "";

    if (!nuevoEstado) {
        alert("Por favor selecciona un estado válido.");
        return;
    }

    fetch("/api/objetos/" + idObjeto + "/estado", {
        method: "PUT",
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + token
        },
        body: JSON.stringify({ estado: nuevoEstado })
    })
    .then(function(respuesta) {
        return respuesta.json().then(function(datos) {
            if (respuesta.ok) {
                alert("¡Estado del objeto " + idObjeto + " actualizado a '" + nuevoEstado + "' exitosamente!");
                window.location.reload();
            } else {
                alert("Error: " + (datos.mensaje || "No autorizado"));
            }
        });
    })
    .catch(function(error) {
        alert("Error de conexión al actualizar el estado.");
    });
}

function eliminarObjeto(idObjeto) {
    var token = localStorage.getItem("tokenJwt");

    if (!token) {
        alert("⚠️ ACCESO DENEGADO: Debes iniciar sesión con JWT para eliminar registros.");
        window.location.href = "/login";
        return;
    }

    if (!confirm("¿Estás seguro de eliminar el objeto ID " + idObjeto + "?")) {
        return;
    }

    fetch("/api/objetos/" + idObjeto, {
        method: "DELETE",
        headers: {
            "Authorization": "Bearer " + token
        }
    })
    .then(function(respuesta) {
        return respuesta.json().then(function(datos) {
            if (respuesta.ok) {
                alert(datos.mensaje);
                window.location.reload();
            } else {
                alert("Error: " + (datos.mensaje || "No autorizado"));
            }
        });
    })
    .catch(function(error) {
        alert("Error de conexión al eliminar.");
    });
}
