from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    # URLs para Evento
    path('evento/gestionar', views.EventoListView.as_view(), name='evento_list'),
    path('evento/crear/', views.EventoCreateView.as_view(), name='crear_evento'),
    path('evento/<int:pk>/', views.EventoDetailView.as_view(), name='evento_detail'),
    path('evento/editar/<int:pk>/', views.EventoUpdateView.as_view(), name='evento_update'),
    path('evento/<int:pk>/eliminar/', views.EventoDeleteView.as_view(), name='evento_delete'),
    path('evento/<int:pk>/cancelar/', views.EventoCancelView.as_view(), name='evento_cancel'),
    
    # Datos para el dashboard de eventos
    path('dashboard/eventos/', views.dashboard_eventos_data, name='dashboard_eventos_data'),
]
