document.addEventListener('DOMContentLoaded', function() {
    // Obtener referencia al modal de cancelación
    const cancelModalElement = document.getElementById('cancelarReservaModal');
    let cancelModal = null;
    
    // Inicializar el modal solo si existe
    if (cancelModalElement) {
        cancelModal = new bootstrap.Modal(cancelModalElement);
    }
    
    // Manejar clic en el botón de cancelar reserva
    document.addEventListener('click', function(e) {
        if (e.target.closest('.cancelar-reserva-btn')) {
            e.preventDefault();
            const button = e.target.closest('.cancelar-reserva-btn');
            const reservaId = button.getAttribute('data-reserva-id');
            const form = document.getElementById('cancelarReservaForm');
            
            if (form) {
                form.action = `/reservations/reserva/${reservaId}/cancelar/`;
                console.log('Form action actualizado a:', form.action);
                
                if (cancelModal) {
                    cancelModal.show();
                }
            }
        }
    });

    // Manejar el envío del formulario
    const form = document.getElementById('cancelarReservaForm');
    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const submitButton = form.querySelector('button[type="submit"]');
            const originalButtonText = submitButton.innerHTML;
            
            // Mostrar estado de carga
            submitButton.disabled = true;
            submitButton.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Cancelando...';
            
            // Obtener el token CSRF del formulario
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
            
            // Enviar la petición
            fetch(form.action, {
                method: 'POST',
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                    'X-CSRFToken': csrfToken
                }
            })
            .then(response => {
                if (!response.ok) {
                    throw new Error('Error en la respuesta del servidor');
                }
                return response.json();
            })
            .then(data => {
                if (!data.success) {
                    throw new Error(data.error || 'Error al cancelar la reserva');
                }
                
                // Cerrar el modal
                if (cancelModal) {
                    cancelModal.hide();
                } else {
                    // Cierre manual si no hay instancia
                    const modalElement = document.getElementById('cancelarReservaModal');
                    if (modalElement) {
                        modalElement.classList.remove('show');
                        modalElement.style.display = 'none';
                        modalElement.setAttribute('aria-hidden', 'true');
                        
                        // Limpiar el backdrop
                        const backdrop = document.querySelector('.modal-backdrop');
                        if (backdrop) {
                            backdrop.remove();
                        }
                        
                        // Restaurar el body
                        document.body.classList.remove('modal-open');
                        document.body.style.overflow = '';
                    }
                }
                
                // Recargar la página después de un pequeño retraso
                setTimeout(() => {
                    window.location.reload();
                }, 100);
            })
            .catch(error => {
                console.error('Error:', error);
                
                // Mostrar mensaje de error
                const toastEl = document.getElementById('toastError');
                const toastBody = document.getElementById('toastErrorBody');
                if (toastEl && toastBody) {
                    toastBody.textContent = error.message || 'Error al cancelar la reserva';
                    const toast = new bootstrap.Toast(toastEl);
                    toast.show();
                }
                
                // Restaurar el estado del botón
                submitButton.disabled = false;
                submitButton.innerHTML = originalButtonText;
            });
        });
    }
});
