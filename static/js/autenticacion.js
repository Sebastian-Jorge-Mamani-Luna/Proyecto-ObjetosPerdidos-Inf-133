//NOEMI SARAVIA MORALES 


document.addEventListener("DOMContentLoaded", function() {
    var token = localStorage.getItem("tokenJwt");
    var botonAcceder = document.getElementById("botonAcceder");
    var botonCerrar = document.getElementById("botonCerrarSesion");
    if (token) {
        botonAcceder.classList.add("d-none");
        botonCerrar.classList.remove("d-none");
    }

});

function cerrarSesion() {
    localStorage.removeItem("tokenJwt");
    alert("Sesion cerrada correctamente.");
    window.location.href = "/login";

}
