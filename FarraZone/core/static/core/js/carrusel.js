document.addEventListener('DOMContentLoaded', function() {
    const carrusel = document.querySelector('.carrusel');
    const contenedor = document.querySelector('.carrusel-contenedor');
    const tarjetas = document.querySelectorAll('.tarjeta');
    const btnIzquierda = document.querySelector('.btn-carrusel.izquierda');
    const btnDerecha = document.querySelector('.btn-carrusel.derecha');
    
    // Si no hay tarjetas, no hacer nada
    if (tarjetas.length === 0) return;
    
    // Clonar las tarjetas para el efecto infinito
    tarjetas.forEach(tarjeta => {
        const clon = tarjeta.cloneNode(true);
        contenedor.appendChild(clon);
    });
    
    // Configurar el ancho del contenedor para que sea el doble del ancho de las tarjetas
    const anchoTarjeta = tarjetas[0].offsetWidth + 24; // 24px por el gap
    contenedor.style.width = `${anchoTarjeta * tarjetas.length * 2}px`;
    
    // Variables para el control del carrusel
    let posicion = 0;
    const totalTarjetas = tarjetas.length;
    const totalAncho = anchoTarjeta * totalTarjetas;
    let animacionId;
    let velocidad = 1.5; // Velocidad de desplazamiento (píxeles por frame)
    let direccion = 1; // 1 para derecha, -1 para izquierda
    let pausado = false;
    
    // Función para mover el carrusel
    function moverCarrusel() {
        if (pausado) return;
        
        posicion += velocidad * direccion;
        
        // Si llegamos al final, volver al inicio sin notar el cambio
        if (posicion >= totalAncho) {
            posicion = 0;
        } else if (posicion <= -totalAncho) {
            posicion = 0;
        }
        
        contenedor.style.transform = `translateX(${-posicion}px)`;
        animacionId = requestAnimationFrame(moverCarrusel);
    }
    
    // Iniciar la animación
    moverCarrusel();
    
    // Event listeners para los botones
    btnIzquierda.addEventListener('click', () => {
        direccion = -1;
        if (pausado) {
            pausado = false;
            moverCarrusel();
        }
    });
    
    btnDerecha.addEventListener('click', () => {
        direccion = 1;
        if (pausado) {
            pausado = false;
            moverCarrusel();
        }
    });
    
    // Pausar al pasar el ratón por encima
    carrusel.addEventListener('mouseenter', () => {
        pausado = true;
    });
    
    // Reanudar al quitar el ratón
    carrusel.addEventListener('mouseleave', () => {
        pausado = false;
        moverCarrusel();
    });
    
    // Manejar el evento de redimensionamiento de la ventana
    window.addEventListener('resize', () => {
        // Recalcular el ancho de las tarjetas
        const nuevaAnchoTarjeta = tarjetas[0].offsetWidth + 24;
        contenedor.style.width = `${nuevaAnchoTarjeta * totalTarjetas * 2}px`;
    });
});
