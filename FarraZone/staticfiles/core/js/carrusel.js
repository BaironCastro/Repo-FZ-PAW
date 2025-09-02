document.addEventListener("DOMContentLoaded", function () {
    const carrusel = document.querySelector(".carrusel-contenedor");
    const btnIzquierda = document.querySelector(".btn-carrusel.izquierda");
    const btnDerecha = document.querySelector(".btn-carrusel.derecha");
    
    const tarjetas = document.querySelectorAll(".tarjeta");
    const anchoTarjeta = 215; // Ancho de tarjeta + gap
    const totalTarjetas = tarjetas.length;

    let desplazamiento = -totalTarjetas * anchoTarjeta; // Inicia en la mitad
    carrusel.style.transform = `translateX(${desplazamiento}px)`;

    // 🔁 DUPLICAR ELEMENTOS PARA LOOP INFINITO
    tarjetas.forEach(tarjeta => {
        carrusel.appendChild(tarjeta.cloneNode(true)); // Agregar duplicados al final
        carrusel.insertBefore(tarjeta.cloneNode(true), carrusel.firstChild); // Agregar al inicio
    });

    function moverCarrusel(direccion) {
        if (direccion === "derecha") {
            desplazamiento -= anchoTarjeta;
        } else {
            desplazamiento += anchoTarjeta;
        }

        carrusel.style.transition = "transform 0.5s ease-out"; // Movimiento suave
        carrusel.style.transform = `translateX(${desplazamiento}px)`;

        // 🌟 Al final del movimiento, resetear posición sin que se note
        setTimeout(() => {
            if (desplazamiento <= -(totalTarjetas * anchoTarjeta * 2)) {
                carrusel.style.transition = "none"; // Eliminar animación
                desplazamiento = -totalTarjetas * anchoTarjeta; // Volver al inicio
                carrusel.style.transform = `translateX(${desplazamiento}px)`;
            }
            if (desplazamiento >= 0) {
                carrusel.style.transition = "none";
                desplazamiento = -totalTarjetas * anchoTarjeta;
                carrusel.style.transform = `translateX(${desplazamiento}px)`;
            }
        }, 500);
    }

    btnDerecha.addEventListener("click", () => moverCarrusel("derecha"));
    btnIzquierda.addEventListener("click", () => moverCarrusel("izquierda"));
});
