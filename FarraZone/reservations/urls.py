from django.urls import path
from . import views
from .views import GestionReservasView

app_name = 'reservations'

urlpatterns = [
    # URLs para TipoReserva
    path('tipo-reserva/', views.TipoReservaListView.as_view(), name='tipo_reserva_list'),
    path('tipo-reserva/crear/', views.TipoReservaCreateView.as_view(), name='tipo_reserva_create'),
    path('tipo-reserva/<int:pk>/', views.TipoReservaDetailView.as_view(), name='tipo_reserva_detail'),
    path('tipo-reserva/<int:pk>/editar/', views.TipoReservaUpdateView.as_view(), name='tipo_reserva_update'),
    path('tipo-reserva/<int:pk>/eliminar/', views.TipoReservaDeleteView.as_view(), name='tipo_reserva_delete'),

    # URLs para Reserva
    path('reserva/', views.ReservaListView.as_view(), name='reserva_list'),
    path('reserva/crear/bar/<int:bar_id>/', views.crear_reserva_bar, name='crear_reserva_bar'),
    path('reserva/crear/evento/<int:evento_id>/', views.crear_reserva_evento, name='crear_reserva_evento'),
    path('reserva/crear/', views.ReservaCreateView.as_view(), name='reserva_create'),
    path('reserva/<int:pk>/', views.ReservaDetailView.as_view(), name='reserva_detail'),
    
    path('reserva/<int:pk>/eliminar/', views.eliminar_reserva, name='eliminar_reserva'),
    path('reserva/<int:pk>/cancelar/', views.CancelarReservaView.as_view(), name='cancelar_reserva'),
    path('reserva/<int:pk>/editar/', views.ReservaUpdateView.as_view(), name='reserva_update'),
    
    # Gestión de reservas para el gestor del bar
    path('gestion-reservas/', GestionReservasView.as_view(), name='gestion_reservas'),
    path('gestion-reservas/<int:pk>/', views.GestorReservaDetailView.as_view(), name='gestor_reserva_detail'),
    path('gestion-reservas/<int:pk>/actualizar-estado/', views.ActualizarEstadoReservaView.as_view(), name='actualizar_estado_reserva'),
    
    # Datos para el dashboard de reservas
    path('dashboard/reservas/', views.dashboard_reservas_data, name='dashboard_reservas_data'),
]
