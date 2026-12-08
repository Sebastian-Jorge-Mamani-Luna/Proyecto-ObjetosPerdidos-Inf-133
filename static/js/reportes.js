//SEBAS ORIHUELA
document.addEventListener("DOMContentLoaded", function() {
    fetch("/api/reportes/estadisticas")
    .then(function(respuesta) {
        return respuesta.json();
    })
    .then(function(datos) {
        document.getElementById("tarjetaTotal").innerText = datos.totalRegistros || 0;
        document.getElementById("tarjetaRecuperados").innerText = datos.totalRecuperados || 0;
        document.getElementById("tarjetaPendientes").innerText = datos.totalPendientes || 0;
        document.getElementById("tarjetaExtraviados").innerText = datos.totalExtraviados || 0;

        var tablaLugares = document.getElementById("tablaReporteLugares");
        if (tablaLugares && datos.lugares) {
            tablaLugares.innerHTML = "";
            if (datos.lugares.length === 0) {
                tablaLugares.innerHTML = '<tr><td colspan="4" class="text-center text-muted">No hay reportes registrados.</td></tr>';
                return;
            }
            datos.lugares.forEach(function(lugar) {
                var tr = document.createElement("tr");
                tr.innerHTML = '<td class="fw-bold">' + lugar.ubicacion + '</td>' +
                               '<td><span class="badge bg-primary fs-6">' + lugar.totalReportes + '</span></td>' +
                               '<td><span class="badge bg-success fs-6">' + lugar.recuperados + '</span></td>' +
                               '<td><span class="badge bg-warning text-dark fs-6">' + lugar.pendientes + '</span></td>';
                tablaLugares.appendChild(tr);
            });
        }
    })
    .catch(function(error) {
        console.error("Error al obtener estadísticas:", error);
    });
});