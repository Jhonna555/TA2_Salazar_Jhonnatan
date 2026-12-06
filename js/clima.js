
/* =========================================================
   SANTA CLARA GARDENS - TRABAJO AUTÓNOMO 2
   Autor: Jhonnatan Salazar
   Reporteador de clima mediante API REST
========================================================= */

$(document).ready(function () {

    const $boton = $("#btnActualizarClima");
    const $estado = $("#estadoClima");

    async function cargarClima() {

        // Evitar consultas simultáneas.
        $boton.prop("disabled", true)
              .text("Consultando...");

        $estado.removeClass("success error")
               .text("Obteniendo información meteorológica...");

        try {

            // Consultar nuestra API REST desarrollada en Flask.
            const respuesta = await fetch("/api/clima", {
                method: "GET",
                cache: "no-store",
                headers: {
                    "Accept": "application/json"
                }
            });

            // Convertir la respuesta JSON.
            const resultado = await respuesta.json();

            // Comprobar el resultado de la solicitud.
            if (!respuesta.ok || !resultado.ok) {

                throw new Error(
                    resultado.mensaje ||
                    "No fue posible consultar el clima."
                );

            }

            const clima = resultado.clima;

            // Mostrar la ubicación.
            $("#ubicacionClima").text(clima.ubicacion);

            // Mostrar temperatura.
            $("#temperaturaClima").text(
                Number(clima.temperatura).toFixed(2) + " °C"
            );

            // Mostrar humedad.
            $("#humedadClima").text(
                clima.humedad + " %"
            );

            // Mostrar descripción del clima.
            $("#descripcionClima").text(
                clima.descripcion
            );

            // Mostrar velocidad del viento.
            $("#vientoClima").text(
                Number(clima.viento).toFixed(2) + " m/s"
            );

            // Mostrar el icono meteorológico.
            if (/^\d{2}[dn]$/.test(clima.icono)) {

                $("#iconoClima")
                    .attr(
                        "src",
                        "https://openweathermap.org/img/wn/" +
                        clima.icono + "@2x.png"
                    )
                    .attr("alt", clima.descripcion)
                    .prop("hidden", false);

            } else {

                $("#iconoClima").prop("hidden", true);

            }

            // Convertir la fecha Unix a formato local.
            const fecha = new Date(
                clima.fecha_actualizacion * 1000
            );

            const fechaFormateada = fecha.toLocaleString(
                "es-EC",
                {
                    timeZone: "America/Guayaquil",
                    dateStyle: "medium",
                    timeStyle: "short"
                }
            );

            $("#actualizacionClima").text(
                "Datos meteorológicos del: " +
                fechaFormateada
            );

            // Confirmar la consulta exitosa.
            $estado.removeClass("error")
                   .addClass("success")
                   .text("Información obtenida correctamente.");

        } catch (error) {

            // Gestionar posibles errores de la API.
            $estado.removeClass("success")
                   .addClass("error")
                   .text(
                       "No se pudo actualizar el clima. " +
                       error.message
                   );

            console.error("Error meteorológico:", error);

        } finally {

            // Habilitar nuevamente el botón.
            $boton.prop("disabled", false)
                  .text("Actualizar clima");

        }

    }

    // Consultar automáticamente al abrir la página.
    cargarClima();

    // Permitir una nueva consulta mediante el botón.
    $boton.on("click", cargarClima);

});
