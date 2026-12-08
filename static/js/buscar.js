document.addEventListener("DOMContentLoaded", function() {
    var botonBuscar = document.getElementById("botonBuscar");
    var botonLimpiar = document.getElementById("botonLimpiar");

    if (botonBuscar) {
        botonBuscar.addEventListener("click", ejecutarBusqueda);
    }

    if (botonLimpiar) {
        botonLimpiar.addEventListener("click", function() {
            document.getElementById("filtroCategoria").value = "";
            document.getElementById("filtroFecha").value = "";
            document.getElementById("filtroUbicacion").value = "";
            ejecutarBusqueda();
        });
    }

    function ejecutarBusqueda() {
        var cat = document.getElementById("filtroCategoria").value;
        var fec = document.getElementById("filtroFecha").value;
        var ubi = document.getElementById("filtroUbicacion").value;

        var url = "/api/objetos/buscar?categoria=" + encodeURIComponent(cat) +
                  "&fecha=" + encodeURIComponent(fec) +
                  "&ubicacion=" + encodeURIComponent(ubi);

        fetch(url)
        .then(function(respuesta) {
            return respuesta.json();
        })
        .then(function(lista) {
            var tbody = document.getElementById("tablaResultadosFiltro");
            tbody.innerHTML = "";

            if (lista.length === 0) {
                tbody.innerHTML = '<tr><td colspan="7" class="text-center text-muted">No se encontraron objetos con los filtros seleccionados.</td></tr>';
                return;
            }

            lista.forEach(function(item) {
                var tr = document.createElement("tr");
                tr.innerHTML = '<td>' + item.id_objeto + '</td>' +
                               '<td>' + item.descripcion + '</td>' +
                               '<td>' + item.categoria + '</td>' +
                               '<td><span class="badge bg-secondary">' + item.tipo_reporte + '</span></td>' +
                               '<td>' + item.fecha_registro + '</td>' +
                               '<td><span class="badge bg-info">' + item.estado + '</span></td>' +
                               '<td>' + item.ubicacion + '</td>';
                tbody.appendChild(tr);
            });
        })
        .catch(function(error) {
            console.error("Error al filtrar:", error);
        });
    }
});