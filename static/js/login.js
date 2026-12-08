//JAFET

document.addEventListener("DOMContentLoaded", function() {
    var formulario = document.getElementById("formularioLogin");
    if (!formulario) return;

    formulario.addEventListener("submit", function(evento) {
        evento.preventDefault();
        var nombreUsuario = document.getElementById("cajaTextoUsuario").value;
        var claveAcceso = document.getElementById("cajaTextoPassword").value;
        var cajaError = document.getElementById("cajaAlertaError");

        fetch("/api/login", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ nombreUsuario: nombreUsuario, claveAcceso: claveAcceso })
        })
        .then(function(respuesta) {
            return respuesta.json().then(function(datos) {
                if (respuesta.ok) {
                    localStorage.setItem("tokenJwt", datos.token);
                    alert("¡Autenticación JWT exitosa!");
                    window.location.href = "/";
                } else {
                    cajaError.innerText = datos.mensaje || "Credenciales incorrectas";
                    cajaError.classList.remove("d-none");
                }
            });
        })
        .catch(function(error) {
            cajaError.innerText = "Error de conexión con el servidor";
            cajaError.classList.remove("d-none");
        });
    });
});