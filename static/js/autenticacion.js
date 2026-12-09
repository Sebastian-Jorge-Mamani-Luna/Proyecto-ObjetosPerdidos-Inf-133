//NOEMI SARAVIA MORALES 

document.addEventListener("DOMContentLoaded", function() {
    var token = localStorage.getItem("tokenJwt");
    var botonAcceder = document.getElementById("botonAcceder");
    var botonCerrar = document.getElementById("botonCerrarSesion");

    if (token) {
        if (botonAcceder) botonAcceder.classList.add("d-none");
        if (botonCerrar) botonCerrar.classList.remove("d-none");
    }
});

function cerrarSesion() {
    localStorage.removeItem("tokenJwt");
    alert("Sesión cerrada.");
    window.location.href = "/login";
}
