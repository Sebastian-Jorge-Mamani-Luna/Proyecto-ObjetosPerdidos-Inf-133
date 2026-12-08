document.addEventListener("DOMContentLoaded", function() {
    var formulario = document.getElementById("formularioNuevoObjeto");
    if (!formulario) return;

    formulario.addEventListener("submit", function(evento) {
        evento.preventDefault();
        var token = localStorage.getItem("tokenJwt");

        if (!token) {
            alert("⚠️ ACCESO DENEGADO: Debes iniciar sesión con JWT para registrar objetos.");
            window.location.href = "/login";
            return;
        }

        var datosObjeto = {
            descripcion: document.getElementById("cajaDescripcion").value,
            categoria: document.getElementById("comboCategoria").value,
            tipoReporte: document.getElementById("comboTipoReporte").value,
            fechaRegistro: document.getElementById("cajaFecha").value,
            idUbicacion: document.getElementById("comboUbicacion").value,
            idPropietario: 1,
            estado: "reportado"
        };

        fetch("/api/objetos", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": "Bearer " + token
            },
            body: JSON.stringify(datosObjeto)
        })
        .then(function(respuesta) {
            return respuesta.json().then(function(datos) {
                if (respuesta.ok) {
                    alert("¡Objeto registrado exitosamente!");
                    window.location.href = "/";
                } else {
                    alert("Error: " + (datos.mensaje || "No se pudo registrar"));
                }
            });
        })
        .catch(function(error) {
            alert("Error de conexión al guardar el objeto.");
        });
    });
});