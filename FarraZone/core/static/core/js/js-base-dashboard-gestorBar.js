// Estado de la sidebar
let sidebarCollapsed = false;
const SIDEBAR_EXPANDED_WIDTH = 280;
const SIDEBAR_COLLAPSED_WIDTH = 70;

// Alternar sidebar
function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    const mainContent = document.getElementById('mainContent');
    const footer = document.querySelector('.footer');

    sidebarCollapsed = !sidebarCollapsed;
    sidebar.classList.toggle('sidebar-collapsed');

    if (sidebarCollapsed) {
        sidebar.classList.add('sidebar-collapsed');
        mainContent.classList.add('main-content-collapsed');
        mainContent.classList.remove('main-content');

        // Agregar clase al footer para sidebar colapsada
        footer.classList.add('footer-collapsed');
        
        // Cerrar todos los submenús al contraer
        document.querySelectorAll('.submenu.show').forEach(menu => {
            menu.classList.remove('show');
        });
    } else {
        sidebar.classList.remove('sidebar-collapsed');
        mainContent.classList.remove('main-content-collapsed');
        mainContent.classList.add('main-content');

        // Remover clase del footer para sidebar expandida
        footer.classList.remove('footer-collapsed');

        // Ocultar todos los menús flotantes al expandir
        document.querySelectorAll('.floating-menu.show').forEach(menu => {
            menu.classList.remove('show');
        });
    }
}

// Manejar menús flotantes
document.addEventListener('DOMContentLoaded', function () {
    // Mostrar menú flotante al hacer clic en un ítem (modo colapsado)
    document.querySelectorAll('.menu-item').forEach(item => {
        item.addEventListener('click', function (e) {
            if (sidebarCollapsed) {
                e.stopPropagation();
                const targetId = this.getAttribute('data-target');
                const menu = document.getElementById(targetId);

                // Posicionar el menú
                const rect = this.getBoundingClientRect();
                menu.style.top = `${rect.top}px`;

                // Ocultar otros menús y mostrar este
                document.querySelectorAll('.floating-menu.show').forEach(m => {
                    if (m !== menu) m.classList.remove('show');
                });
                menu.classList.toggle('show');
            }
        });
    });

    // Mostrar submenú al hacer clic en un ítem (modo expandido)
    document.querySelectorAll('.menu-item').forEach(item => {
        item.addEventListener('click', function (e) {
            if (!sidebarCollapsed) {
                e.stopPropagation();
                const submenu = this.nextElementSibling.nextElementSibling;
                submenu.classList.toggle('show');
            }
        });
    });

    // Ocultar menús flotantes al hacer clic fuera
    document.addEventListener('click', function () {
        if (sidebarCollapsed) {
            document.querySelectorAll('.floating-menu.show').forEach(menu => {
                menu.classList.remove('show');
            });
        }
    });

    // Prevenir que el clic en el menú lo cierre
    document.querySelectorAll('.floating-menu, .submenu').forEach(menu => {
        menu.addEventListener('click', function (e) {
            e.stopPropagation();
        });
    });
});
