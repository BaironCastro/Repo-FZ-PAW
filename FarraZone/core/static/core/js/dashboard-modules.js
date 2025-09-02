// Variables globales
let reservationsChart = null;
let currentFilter = 'all';
let currentStartDate = moment().subtract(6, 'days');
let currentEndDate = moment();
let csrfToken = document.querySelector('[name=csrfmiddlewaretoken]')?.value;
let eventsChart = null;
let currentEventsFilter = '30';

// Función para formatear fechas
function formatDate(date) {
    if (!date) return '';
    if (date === 'all') return '';
    return moment(date).format('YYYY-MM-DD');
}

// Función para mostrar/ocultar el loader
function toggleLoader(show = true) {
    const loader = document.getElementById('reservationsLoading');
    if (loader) {
        loader.classList.toggle('d-none', !show);
    }
}

// Función para obtener los datos de reservas
async function fetchReservationsData() {
    const url = new URL('/reservations/dashboard/reservas/', window.location.origin);
    
    console.log('=== Parámetros de la petición ===');
    
    // Solo agregar parámetros de fecha si no es 'Todos los Tiempos'
    if (currentStartDate !== 'all' && currentEndDate !== 'all' && currentStartDate && currentEndDate) {
        const startDate = formatDate(currentStartDate);
        const endDate = formatDate(currentEndDate);
        console.log(`Filtrando por fechas: ${startDate} a ${endDate}`);
        url.searchParams.append('start_date', startDate);
        url.searchParams.append('end_date', endDate);
    } else {
        console.log('Solicitando TODOS los registros (sin filtro de fecha)');
    }
    
    // Agregar filtro de tipo si no es 'all'
    if (currentFilter !== 'all') {
        url.searchParams.append('tipo', currentFilter);
    }

    try {
        toggleLoader(true);
        
        const response = await fetch(url.toString(), {
            method: 'GET',
            headers: {
                'Accept': 'application/json',
                'X-Requested-With': 'XMLHttpRequest',
                'X-CSRFToken': csrfToken
            },
            credentials: 'same-origin'
        });

        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            throw new Error(errorData.message || 'Error al cargar los datos');
        }

        return await response.json();
    } catch (error) {
        console.error('Error:', error);
        throw error;
    } finally {
        toggleLoader(false);
    }
}

// Función para actualizar las tarjetas de resumen
function updateSummaryCards(data) {
    console.log('Actualizando tarjetas con datos:', data);
    
    // Actualizar total de reservas
    const totalReservas = data.total_reservas || 0;
    document.getElementById('totalReservations').textContent = totalReservas.toLocaleString();
    
    // Actualizar promedio por reserva
    const avgReservation = data.promedio_por_reserva || 0;
    document.getElementById('averagePerReservation').textContent = 
        `$${avgReservation.toLocaleString(undefined, {minimumFractionDigits: 0, maximumFractionDigits: 0})}`;
    
    // Actualizar contadores de estado
    const status = data.status_counts || {};
    document.getElementById('activeCount').textContent = status.ACTIVA || '0';
    document.getElementById('pendingCount').textContent = status.PENDIENTE_POR_PAGO || '0';
    document.getElementById('toPayCount').textContent = status['POR PAGAR'] || '0';
    document.getElementById('cancelledCount').textContent = 
        (parseInt(status.CANCELADA || 0) + parseInt(status.RECHAZADA || 0)).toString();
    
    // Actualizar barras de progreso
    const total = Math.max(1, totalReservas);
    document.getElementById('activeProgress').style.width = `${(status.ACTIVA || 0) / total * 100}%`;
    document.getElementById('pendingProgress').style.width = `${(status.PENDIENTE_POR_PAGO || 0) / total * 100}%`;
    document.getElementById('toPayProgress').style.width = `${(status['POR PAGAR'] || 0) / total * 100}%`;
    document.getElementById('cancelledProgress').style.width = 
        `${((status.CANCELADA || 0) + (status.RECHAZADA || 0)) / total * 100}%`;
    
    // Actualizar estadísticas de asistencia
    const asistencia = data.asistencias || {};
    const asistieron = parseInt(asistencia.asistieron || 0);
    const noAsistieron = parseInt(asistencia.no_asistieron || 0);
    const totalAsistencia = asistieron + noAsistieron;
    const porcentajeAsistencia = totalAsistencia > 0 ? Math.round((asistieron / totalAsistencia) * 100) : 0;
    
    // Actualizar elementos de asistencia solo si existen
    const attendedElement = document.getElementById('attendedCount');
    const notAttendedElement = document.getElementById('notAttendedCount');
    const attendanceRateElement = document.getElementById('attendanceRate');
    const attendanceProgressElement = document.getElementById('attendanceProgress');
    
    if (attendedElement) attendedElement.textContent = asistieron;
    if (notAttendedElement) notAttendedElement.textContent = noAsistieron;
    if (attendanceRateElement) attendanceRateElement.textContent = `${porcentajeAsistencia}%`;
    if (attendanceProgressElement) attendanceProgressElement.style.width = `${porcentajeAsistencia}%`;
    
    console.log('Tarjetas actualizadas correctamente');
}

// Función para inicializar o actualizar el gráfico de reservas
function updateChart(data) {
    const ctx = document.getElementById('reservationsChart');
    if (!ctx) {
        console.error('No se encontró el elemento del gráfico');
        return;
    }

    // Asegurarse de que los datos diarios tengan el formato correcto
    const dailyData = data.daily_data || {};
    const labels = dailyData.labels || [];
    const values = dailyData.values || [];
    
    console.log('Datos para el gráfico:', { labels, values });
    
    if (reservationsChart) {
        // Actualizar datos del gráfico existente
        reservationsChart.data.labels = labels;
        reservationsChart.data.datasets[0].data = values;
        reservationsChart.update();
        return;
    }

    // Crear nuevo gráfico
    reservationsChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Reservas',
                data: values,
                borderColor: 'rgba(13, 110, 253, 1)',
                backgroundColor: 'rgba(13, 110, 253, 0.1)',
                borderWidth: 2,
                tension: 0.3,
                fill: true
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return `Reservas: ${context.raw}`;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: { 
                        precision: 0,
                        stepSize: 1
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            }
        }
    });
}

// Función para inicializar el date range picker de reservas
function initDateRangePicker() {
    const $dateRange = $('#reservationsDateRange');
    
    // Destruir cualquier instancia previa
    if ($dateRange.data('daterangepicker')) {
        $dateRange.data('daterangepicker').remove();
    }
    
    // Configuración simplificada
    const options = {
        startDate: currentStartDate === 'all' ? moment().subtract(6, 'days') : currentStartDate,
        endDate: currentEndDate === 'all' ? moment() : currentEndDate,
        locale: {
            format: 'DD/MM/YYYY',
            applyLabel: 'Aplicar',
            cancelLabel: 'Cancelar',
            daysOfWeek: ['Dom', 'Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb'],
            monthNames: [
                'Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio',
                'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre'
            ],
            firstDay: 1,
            customRangeLabel: 'Rango Personalizado'
        },
        ranges: {
            'Hoy': [moment(), moment()],
            'Ayer': [moment().subtract(1, 'days'), moment().subtract(1, 'days')],
            'Últimos 7 Días': [moment().subtract(6, 'days'), moment()],
            'Últimos 30 Días': [moment().subtract(29, 'days'), moment()],
            'Este Mes': [moment().startOf('month'), moment().endOf('month')],
            'Mes Pasado': [moment().subtract(1, 'month').startOf('month'), 
                          moment().subtract(1, 'month').endOf('month')],
            'Todos los Tiempos': [moment('2020-01-01'), moment()]
        },
        alwaysShowCalendars: true,
        showDropdowns: true,
        autoApply: false,
        opens: 'left',
        drops: 'down',
        parentEl: 'body',
        singleDatePicker: false,
        linkedCalendars: false,
        // Prevenir que se cierre al hacer clic en los selects
        isInvalidDate: function() { return false; }
    };

    // Inicializar el datepicker
    $dateRange.daterangepicker(options);
    
    // Un solo manejador para todos los casos
    $dateRange.off('apply.daterangepicker').on('apply.daterangepicker', function(ev, picker) {
        if (picker.chosenLabel === 'Todos los Tiempos') {
            currentStartDate = 'all';
            currentEndDate = 'all';
            $dateRange.find('span').html('<i class="bi bi-calendar3 me-1"></i> Todos los Tiempos');
        } else {
            // Para rangos personalizados o predefinidos
            currentStartDate = picker.startDate;
            currentEndDate = picker.endDate;
            $dateRange.find('span').html(
                '<i class="bi bi-calendar3 me-1"></i> ' + 
                picker.startDate.format('DD/MM/YYYY') + ' - ' + 
                picker.endDate.format('DD/MM/YYYY')
            );
        }
        loadData();
    });
    
    // Asegurar que el Rango Personalizado esté visible
    setTimeout(function() {
        $('.ranges li[data-range-key="Rango Personalizado"]').show();
    }, 100);
    
    // Prevenir que los dropdowns cierren el datepicker
    $(document).on('mousedown', '.daterangepicker select.monthselect, .daterangepicker select.yearselect', function(e) {
        e.stopPropagation();
        e.stopImmediatePropagation();
        return true;
    });
    
    $(document).on('click', '.daterangepicker select.monthselect, .daterangepicker select.yearselect', function(e) {
        e.stopPropagation();
        e.stopImmediatePropagation();
        return true;
    });
    
    // Actualizar el texto inicial
    updateDateRangeText();
}

// Función para cargar y mostrar los datos de reservas
async function loadData() {
    try {
        const data = await fetchReservationsData();
        updateSummaryCards(data);
        updateChart(data);
        updateDateRangeText();
    } catch (error) {
        console.error('Error al cargar los datos:', error);
        showAlert('Error al cargar los datos. Por favor, intente de nuevo.', 'danger');
    }
}

// Función para mostrar notificaciones
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show position-fixed top-0 end-0 m-3`;
    alertDiv.role = 'alert';
    alertDiv.style.zIndex = '1100';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
    `;
    document.body.appendChild(alertDiv);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

// Función para actualizar el texto del rango de fechas de reservas
function updateDateRangeText() {
    const dateRangeBtn = document.querySelector('#reservationsDateRange');
    if (dateRangeBtn) {
        const span = dateRangeBtn.querySelector('span');
        if (currentStartDate === 'all' && currentEndDate === 'all') {
            dateRangeBtn.innerHTML = '<i class="bi bi-calendar3 me-1"></i> <span>Todos los Tiempos</span>';
        } else {
            const format = 'DD/MM/YYYY';
            const start = moment(currentStartDate).format(format);
            const end = moment(currentEndDate).format(format);
            const dateText = start === end ? start : `${start} - ${end}`;
            dateRangeBtn.innerHTML = `<i class="bi bi-calendar3 me-1"></i> <span>${dateText}</span>`;
        }
    }
}

// Función para inicializar el menú de filtros de reservas
function initFilterMenu() {
    console.log('Inicializando menú de filtros...');
    
    const filterButton = document.getElementById('filterButton');
    const filterMenu = document.getElementById('filterMenu');
    
    console.log('Elementos del menú:', { filterButton, filterMenu });
    
    if (!filterButton || !filterMenu) {
        console.error('No se encontraron los elementos del menú de filtros');
        if (!filterButton) console.error('No se encontró el botón de filtro');
        if (!filterMenu) console.error('No se encontró el menú de filtro');
        return;
    }
    
    console.log('Elementos del menú encontrados correctamente');
    
    // Función para mostrar/ocultar el menú
    function toggleMenu(show = null) {
        const isVisible = show !== null ? show : !filterMenu.classList.contains('show');
        
        if (isVisible) {
            filterMenu.classList.add('show');
            filterButton.setAttribute('aria-expanded', 'true');
            // Enfocar el primer elemento del menú
            const firstOption = filterMenu.querySelector('.filter-option');
            if (firstOption) firstOption.focus();
        } else {
            filterMenu.classList.remove('show');
            filterButton.setAttribute('aria-expanded', 'false');
            // Devolver el foco al botón
            filterButton.focus();
        }
    }
    
    // Mostrar/ocultar menú al hacer clic en el botón
    filterButton.addEventListener('click', function(e) {
        console.log('Botón de filtro clickeado');
        e.stopPropagation();
        e.preventDefault();
        toggleMenu();
    });
    
    // Cerrar menú al hacer clic fuera
    document.addEventListener('click', function() {
        toggleMenu(false);
    });
    
    // Evitar que se cierre al hacer clic en el menú
    filterMenu.addEventListener('click', function(e) {
        e.stopPropagation();
    });
    
    // Manejar clic en opciones del menú
    const options = filterMenu.querySelectorAll('.filter-option');
    options.forEach(option => {
        option.addEventListener('click', function(e) {
            const filterValue = this.getAttribute('data-filter');
            console.log('Filtro seleccionado:', filterValue);
            setFilter(filterValue);
            toggleMenu(false);
            e.preventDefault();
        });
    });
    
    // Manejar teclado para accesibilidad
    filterButton.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' || e.key === ' ' || e.key === 'ArrowDown') {
            e.preventDefault();
            toggleMenu(true);
        }
    });
    
    console.log('Menú de filtros inicializado correctamente');
}

// Inicialización cuando el documento esté listo
function initializeDashboard() {
    console.log('Inicializando dashboard...');
    
    // Inicializar dropdowns de Bootstrap
    const dropdownElementList = [].slice.call(document.querySelectorAll('.dropdown-toggle'));
    const dropdownList = dropdownElementList.map(function (dropdownToggleEl) {
        return new bootstrap.Dropdown(dropdownToggleEl, {
            autoClose: true,
            boundary: 'clippingParents'
        });
    });
    
    // Inicializar date range picker
    initDateRangePicker();
    
    // Inicializar el menú de filtros personalizado
    initFilterMenu();
    
    // Cargar datos iniciales
    loadData();
    
    // Actualizar cada minuto
    setInterval(loadData, 60000);
}

// Función para establecer el filtro de reservas (accesible globalmente) 
window.setFilter = function(filter) {
    console.log('Filtro seleccionado:', filter);
    currentFilter = filter;
    
    // Actualizar el texto del botón según el filtro seleccionado
    const filterText = document.getElementById('filterText');
    if (filterText) {
        switch(filter) {
            case 'all':
                filterText.textContent = 'Todas';
                break;
            case 'RESERVA EN GRUPO':
                filterText.textContent = 'Reservas en Grupo';
                break;
            case 'EVENTO RESERVA':
                filterText.textContent = 'Eventos';
                break;
            default:
                filterText.textContent = 'Filtro';
        }
    }
    
    loadData();
};

// Inicializar cuando el DOM esté listo
function checkDOMAndInitialize() {
    console.log('Verificando elementos del DOM...');
    // Verificar si los elementos necesarios están presentes
    const requiredElements = [
        'reservationsDateRange',
        'filterButton',
        'filterMenu'
    ];
    
    // Verificación detallada
    const elementsStatus = {};
    requiredElements.forEach(id => {
        elementsStatus[id] = !!document.getElementById(id);
        console.log(`Elemento ${id}: ${elementsStatus[id] ? 'Encontrado' : 'No encontrado'}`);
    });
    
    const allElementsExist = requiredElements.every(id => elementsStatus[id]);
    
    if (allElementsExist) {
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', initializeDashboard);
        } else {
            initializeDashboard();
        }
    } else {
        // Reintentar después de un breve retraso si los elementos no están disponibles
        console.log('Algunos elementos no están disponibles, reintentando...');
        setTimeout(checkDOMAndInitialize, 100);
    }
}

console.log('Script dashboard-modules.js cargado');

















//////////////////////
//funciones de eventos para cargar y mostrar los datos de los eventos
//////////////////////


// Función para cargar datos de eventos
async function loadEventsData(days = '30') {
    try {
        console.log(`Loading events data for ${days}...`);
        
        // Mostrar loaders en todas las secciones
        const showLoader = (containerId, message = 'Cargando...') => {
            const container = document.getElementById(containerId);
            if (container) {
                container.innerHTML = `
                    <div class="text-center py-4">
                        <div class="spinner-border spinner-border-sm text-primary" role="status">
                            <span class="visually-hidden">Cargando...</span>
                        </div>
                        <p class="mt-2 mb-0 small text-muted">${message}</p>
                    </div>`;
            }
        };
        
        // Mostrar loaders en todas las secciones
        showLoader('activeEventsList', 'Cargando eventos activos...');
        showLoader('categoryStats', 'Cargando estadísticas...');
        showLoader('eventsByCategory', 'Cargando categorías...');
        
        // Mostrar loader en el gráfico
        const chartContainer = document.querySelector('#eventsChart')?.parentElement;
        if (chartContainer) {
            chartContainer.innerHTML = `
                <div class="text-center py-5">
                    <div class="spinner-border text-primary" role="status">
                        <span class="visually-hidden">Cargando...</span>
                    </div>
                    <p class="mt-2 mb-0 small text-muted">Cargando datos del gráfico...</p>
                </div>`;
        }
        
        // Construir la URL con el parámetro days
        const url = `/events/dashboard/eventos/${days === 'all' ? '?all_time=true' : `?days=${days}`}`;
        console.log('Fetching data from:', url);
        
        const response = await fetch(url);
        
        if (!response.ok) {
            throw new Error(`Error HTTP! estado: ${response.status}`);
        }
        
        const data = await response.json();
        console.log('API Response:', data);
        
        if (data.status === 'success') {
            // Actualizar el dashboard con los datos recibidos
            updateEventsDashboard(data.data);
            
            // Actualizar el texto del rango de fechas en el botón
            const rangeText = document.querySelector('.events-date-range');
            if (rangeText) {
                if (days === 'all') {
                    rangeText.textContent = 'Todos los tiempos';
                } else {
                    const endDate = new Date();
                    const startDate = new Date();
                    startDate.setDate(startDate.getDate() - parseInt(days));
                    rangeText.textContent = `${formatDate(startDate)} - ${formatDate(endDate)}`;
                }
            }
            
            // Mostrar notificación de éxito
            showAlert('Datos actualizados correctamente', 'success');
        } else {
            throw new Error(data.message || 'Error en la respuesta del servidor');
        }
    } catch (error) {
        console.error('Error al cargar datos de eventos:', error);
        
        // Mostrar mensaje de error en el contenedor principal
        const chartContainer = document.querySelector('#eventsChart')?.parentElement;
        if (chartContainer) {
            chartContainer.innerHTML = `
                <div class="alert alert-danger">
                    <i class="bi bi-exclamation-triangle-fill me-2"></i>
                    Error al cargar los datos: ${error.message}
                </div>`;
        }
        
        // Mostrar mensajes de error en las demás secciones
        const showError = (containerId, message) => {
            const container = document.getElementById(containerId);
            if (container) {
                container.innerHTML = `
                    <div class="alert alert-light border text-center py-3">
                        <i class="bi bi-exclamation-circle text-danger me-2"></i>
                        <span class="text-muted">${message}</span>
                    </div>`;
            }
        };
        
        showError('activeEventsList', 'No se pudieron cargar los eventos activos');
        showError('categoryStats', 'No se pudieron cargar las estadísticas');
        showError('eventsByCategory', 'No se pudieron cargar las categorías');
        
        // Mostrar notificación de error
        showAlert(`Error al cargar los datos: ${error.message}`, 'danger');
    } finally {
        // Aquí podrías ocultar cualquier loader global si lo tuvieras
    }
}

// Función para actualizar el dashboard de eventos
function updateEventsDashboard(data) {
    console.log('Updating events dashboard with data:', data);
    
    // Actualizar el total de eventos
    const totalElement = document.querySelector('[data-metric="total-eventos"]');
    if (totalElement) {
        totalElement.textContent = data.total_eventos || 0;
    }
    
    // Actualizar gráfico de evolución
    if (data.evolution_data && data.evolution_data.labels) {
        updateEventsChart(data.evolution_data);
    } else {
        console.warn('No se encontraron datos de evolución para el gráfico');
    }
    
    // Actualizar eventos por categoría (vista resumida)
    if (data.categorias) {
        updateEventsByCategory(data.categorias, data.total_eventos);
    } else {
        console.warn('No se encontraron datos de categorías');
    }
    
    // Actualizar eventos activos si existen los datos
    if (data.eventos_activos) {
        updateActiveEvents(data.eventos_activos);
    } else {
        console.warn('No se encontraron datos de eventos activos');
        const activeEventsContainer = document.getElementById('activeEventsList');
        if (activeEventsContainer) {
            activeEventsContainer.innerHTML = `
                <div class="text-center py-4 text-muted">
                    <i class="bi bi-calendar-x fs-4 d-block mb-2"></i>
                    No hay eventos activos actualmente
                </div>`;
        }
    }
    
    // Actualizar estadísticas detalladas de categorías
    if (data.categorias_estadisticas) {
        updateCategoryStats(data.categorias_estadisticas);
    } else {
        console.warn('No se encontraron estadísticas detalladas de categorías');
        const categoryStatsContainer = document.getElementById('categoryStats');
        if (categoryStatsContainer) {
            categoryStatsContainer.innerHTML = `
                <div class="text-center py-4 text-muted">
                    <i class="bi bi-tags fs-4 d-block mb-2"></i>
                    No hay estadísticas de categorías disponibles
                </div>`;
        }
    }
    
    // Actualizar texto del rango de fechas
    const rangeText = document.querySelector('.events-date-range');
    if (rangeText) {
        const days = document.querySelector('#eventsFilter .dropdown-item.active')?.dataset.days || '30';
        if (days === 'all') {
            rangeText.textContent = 'Todos los tiempos';
        } else {
            const endDate = new Date();
            const startDate = new Date();
            startDate.setDate(startDate.getDate() - parseInt(days));
            rangeText.textContent = `${formatDate(startDate)} - ${formatDate(endDate)}`;
        }
    }
}

// Función para inicializar el dashboard de eventos
function initializeEventsDashboard() {
    console.log('Initializing events dashboard...');
    
    // Verificar si el contenedor principal del dashboard existe
    const dashboardElement = document.querySelector('.dashboard-events');
    if (!dashboardElement) {
        console.log('Events dashboard element not found, skipping initialization');
        return;
    }
    
    // Inicializar el menú de filtros
    initEventsFilterMenu();
    
    // Cargar datos iniciales (últimos 30 días por defecto)
    loadEventsData('30');
}

// Función para inicializar el menú de filtros de eventos
function initEventsFilterMenu() {
    const filterMenu = document.getElementById('eventsFilter');
    if (!filterMenu) {
        console.error('Events filter menu not found');
        return;
    }
    
    // Manejar clic en los elementos del menú
    filterMenu.addEventListener('click', (e) => {
        e.preventDefault();
        
        const target = e.target.closest('.dropdown-item');
        if (!target) return;
        
        // Actualizar el elemento activo
        const activeItem = filterMenu.querySelector('.dropdown-item.active');
        if (activeItem) {
            activeItem.classList.remove('active');
        }
        target.classList.add('active');
        
        // Actualizar el texto del botón
        const button = document.querySelector('.events-filter-btn');
        if (button) {
            button.textContent = target.textContent.trim();
        }
        
        // Cargar datos con el nuevo filtro
        const days = target.dataset.days || '30';
        loadEventsData(days);
    });
    
    console.log('Events filter menu initialized');
}
try {
    console.log('Iniciando verificación del DOM...');
    checkDOMAndInitialize();
    initializeEventsDashboard();
} catch (error) {
    console.error('Error al inicializar el dashboard:', error);
}

// Función para cargar datos de eventos
async function loadEventsData(days = '30') {
    try {
        console.log(`Loading events data for ${days} days...`);
        // Mostrar loader
        const chartContainer = document.querySelector('#eventsChart').parentElement;
        if (!chartContainer) {
            console.error('Chart container not found');
            return;
        }
        chartContainer.innerHTML = '<div class="text-center py-5"><div class="spinner-border text-primary" role="status"><span class="visually-hidden">Cargando...</span></div></div>';
        
        try {
            const url = `/events/dashboard/eventos/?days=${days}`;
            console.log('Fetching data from:', url);
            
            const response = await fetch(url);
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            const data = await response.json();
            console.log('API Response:', data);
            
            if (data.status === 'success') {
                updateEventsDashboard(data.data);
            } else {
                throw new Error(data.message || 'Error en la respuesta del servidor');
            }
        } catch (error) {
            console.error('Error fetching events data:', error);
            showAlert(`Error al cargar los datos: ${error.message}`, 'danger');
            // Show error in the chart container
            chartContainer.innerHTML = `
                <div class="alert alert-danger">
                    <i class="bi bi-exclamation-triangle-fill me-2"></i>
                    Error al cargar los datos: ${error.message}
                </div>
            `;
        }
    } catch (error) {
        console.error('Error al cargar datos de eventos:', error);
        showAlert('Error al cargar los datos de eventos. Por favor, intente nuevamente.', 'danger');
    }
}

// Función para actualizar el dashboard de eventos
function updateEventsDashboard(data) {
    try {
        // Actualizar métricas
        const totalEventos = data.total_eventos || 0;
        const eventosElement = document.querySelector('[data-metric="total-eventos"]');
        if (eventosElement) {
            eventosElement.textContent = totalEventos;
        }
        
        // Actualizar gráfico de evolución
        if (data.grafico_evolucion) {
            updateEventsChart(data.grafico_evolucion);
        }
        
        // Actualizar eventos por categoría
        updateEventsByCategory(data.eventos_por_categoria, totalEventos);
    } catch (error) {
        console.error('Error al actualizar el dashboard de eventos:', error);
        showAlert('Ocurrió un error al actualizar las estadísticas de eventos.', 'danger');
    }
}

// Función para actualizar el gráfico de evolución de eventos
function updateEventsChart(chartData) {
    const ctx = document.getElementById('eventsChart');
    if (!ctx) return;
    
    // Destruir gráfico anterior si existe
    if (eventsChart) {
        eventsChart.destroy();
    }
    
    // Configuración del gráfico
    const config = {
        type: 'line',
        data: {
            labels: chartData.fechas.map(date => {
                // Formatear fecha para mostrar en el eje X
                return new Date(date).toLocaleDateString('es-ES', { month: 'short', day: 'numeric' });
            }),
            datasets: [{
                label: 'Eventos',
                data: chartData.eventos,
                borderColor: '#4e73df',
                backgroundColor: 'rgba(78, 115, 223, 0.05)',
                borderWidth: 2,
                pointBackgroundColor: '#4e73df',
                pointBorderColor: '#fff',
                pointHoverRadius: 5,
                pointHoverBackgroundColor: '#2e59d9',
                pointHoverBorderColor: '#fff',
                pointHitRadius: 10,
                pointBorderWidth: 2,
                tension: 0.3,
                fill: true
            }]
        },
        options: {
            maintainAspectRatio: false,
            responsive: true,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    titleFont: { size: 14, weight: 'bold' },
                    bodyFont: { size: 13 },
                    displayColors: false,
                    callbacks: {
                        label: function(context) {
                            return `Eventos: ${context.parsed.y}`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    grid: {
                        display: false,
                        drawBorder: false
                    },
                    ticks: {
                        maxTicksLimit: 10,
                        maxRotation: 0,
                        autoSkip: true,
                        padding: 10
                    }
                },
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)',
                        drawBorder: false
                    },
                    ticks: {
                        stepSize: 1,
                        precision: 0
                    }
                }
            },
            interaction: {
                intersect: false,
                mode: 'index'
            }
        }
    };
    
    // Crear nuevo gráfico
    eventsChart = new Chart(ctx, config);
}

// Función para actualizar la sección de eventos activos
function updateActiveEvents(activeEvents) {
    const container = document.getElementById('activeEventsList');
    if (!container) return;
    
    if (!activeEvents || activeEvents.length === 0) {
        container.innerHTML = `
            <div class="text-center py-4 text-muted">
                <i class="bi bi-calendar-x fs-4 d-block mb-2"></i>
                No hay eventos activos actualmente
            </div>
        `;
        return;
    }
    
    const items = activeEvents.map(evento => `
        <div class="list-group-item">
            <div class="d-flex w-100 justify-content-between">
                <h6 class="mb-1">${evento.nombre}</h6>
                <span class="badge bg-primary rounded-pill">${evento.num_reservas} reservas</span>
            </div>
            <div class="d-flex w-100 justify-content-between">
                <small class="text-muted">${evento.estado}</small>
                <small class="text-muted">${evento.fecha_inicio}</small>
            </div>
        </div>
    `).join('');
    
    container.innerHTML = `
        <div class="list-group list-group-flush">
            ${items}
        </div>
    `;
}

// Función para actualizar las estadísticas de categorías
function updateCategoryStats(categoriesData) {
    const container = document.getElementById('categoryStats');
    if (!container) return;
    
    if (!categoriesData || categoriesData.length === 0) {
        container.innerHTML = `
            <div class="text-center py-4 text-muted">
                <i class="bi bi-tags fs-4 d-block mb-2"></i>
                No hay datos de categorías disponibles
            </div>
        `;
        return;
    }
    
    const items = categoriesData.map(cat => `
        <div class="mb-4">
            <div class="d-flex justify-content-between mb-2">
                <h6 class="mb-0">${cat.categoria__nombre || 'Sin categoría'}</h6>
                <span class="badge bg-light text-dark">${cat.total} eventos</span>
            </div>
            <div class="progress mb-2" style="height: 6px;">
                <div class="progress-bar bg-success" role="progressbar" 
                     style="width: ${cat.activos_porc}%" 
                     title="Activos: ${cat.activos} (${cat.activos_porc}%)"></div>
                <div class="progress-bar bg-primary" role="progressbar" 
                     style="width: ${cat.finalizados_porc}%" 
                     title="Finalizados: ${cat.finalizados} (${cat.finalizados_porc}%)"></div>
                <div class="progress-bar bg-danger" role="progressbar" 
                     style="width: ${cat.cancelados_porc}%" 
                     title="Cancelados: ${cat.cancelados} (${cat.cancelados_porc}%)"></div>
            </div>
            <div class="d-flex justify-content-between small text-muted">
                <span>${cat.activos} activos</span>
                <span>${cat.finalizados} finalizados</span>
                <span>${cat.cancelados} cancelados</span>
            </div>
        </div>
    `).join('');
    
    container.innerHTML = items;
}

// Función para actualizar la sección de eventos por categoría
function updateEventsByCategory(categories, totalEventos) {
    const container = document.getElementById('eventsByCategory');
    if (!container || !categories || !categories.length) {
        container.innerHTML = '<div class="text-muted">No hay datos de categorías disponibles</div>';
        return;
    }
    
    try {
        // Ordenar por cantidad de eventos (de mayor a menor)
        const sortedCategories = [...categories].sort((a, b) => b.total - a.total);
        
        // Tomar las 5 categorías principales
        const topCategories = sortedCategories.slice(0, 5);
        const othersCount = sortedCategories.slice(5).reduce((sum, cat) => sum + (cat.total || 0), 0);
        
        // Generar HTML para las categorías
        let html = '';
        
        // Colores para las barras
        const colors = [
            '#4e73df', '#1cc88a', '#36b9cc', '#f6c23e', '#e74a3b',
            '#5a5c69', '#858796', '#3a3b45', '#1a1a1a'
        ];
        
        const total = totalEventos || sortedCategories.reduce((sum, cat) => sum + (cat.total || 0), 0);
        
        topCategories.forEach((category, index) => {
            const count = category.total || 0;
            const percentage = total > 0 ? Math.round((count / total) * 100) : 0;
            
            html += `
                <div class="mb-3">
                    <div class="d-flex justify-content-between mb-1">
                        <span class="text-truncate" style="max-width: 70%;" title="${category.categoria__nombre || 'Sin categoría'}">
                            ${category.categoria__nombre || 'Sin categoría'}
                        </span>
                        <span class="text-muted ms-2">${count} (${percentage}%)</span>
                    </div>
                    <div class="progress" style="height: 8px;">
                        <div class="progress-bar" role="progressbar" 
                             style="width: ${percentage}%; background-color: ${colors[index % colors.length]}"
                             aria-valuenow="${percentage}" 
                             aria-valuemin="0" 
                             aria-valuemax="100">
                        </div>
                    </div>
                </div>
            `;
        });
        
        // Agregar "Otros" si hay más de 5 categorías
        if (othersCount > 0) {
            const percentage = total > 0 ? Math.round((othersCount / total) * 100) : 0;
            html += `
                <div class="mt-4 mb-3">
                    <div class="d-flex justify-content-between mb-1">
                        <span>Otras categorías</span>
                        <span class="text-muted">${othersCount} (${percentage}%)</span>
                    </div>
                    <div class="progress" style="height: 8px;">
                        <div class="progress-bar bg-secondary" 
                             role="progressbar" 
                             style="width: ${percentage}%"
                             aria-valuenow="${percentage}" 
                             aria-valuemin="0" 
                             aria-valuemax="100">
                        </div>
                    </div>
                </div>
            `;
        }
        
        container.innerHTML = html || '<div class="text-muted">No hay datos disponibles</div>';
    } catch (error) {
        console.error('Error al actualizar categorías de eventos:', error);
        container.innerHTML = '<div class="text-danger">Error al cargar las categorías</div>';
    }
}




