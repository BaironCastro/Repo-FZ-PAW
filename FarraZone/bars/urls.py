from django.urls import path
from . import views

app_name = 'bars'

urlpatterns = [
    # URLs para TipoMusica
    path('tipo-musica/', views.TipoMusicaListView.as_view(), name='tipo_musica_list'),
    path('tipo-musica/crear/', views.TipoMusicaCreateView.as_view(), name='tipo_musica_create'),
    path('tipo-musica/<int:pk>/', views.TipoMusicaDetailView.as_view(), name='tipo_musica_detail'),
    path('tipo-musica/<int:pk>/editar/', views.TipoMusicaUpdateView.as_view(), name='tipo_musica_update'),
    path('tipo-musica/<int:pk>/eliminar/', views.TipoMusicaDeleteView.as_view(), name='tipo_musica_delete'),

    # URLs para Localidad
    path('localidad/', views.LocalidadListView.as_view(), name='localidad_list'),
    path('localidad/crear/', views.LocalidadCreateView.as_view(), name='localidad_create'),
    path('localidad/<int:pk>/', views.LocalidadDetailView.as_view(), name='localidad_detail'),
    path('localidad/<int:pk>/editar/', views.LocalidadUpdateView.as_view(), name='localidad_update'),
    path('localidad/<int:pk>/eliminar/', views.LocalidadDeleteView.as_view(), name='localidad_delete'),

    # URLs para Ubicacion
    path('ubicacion/', views.UbicacionListView.as_view(), name='ubicacion_list'),
    path('ubicacion/crear/', views.UbicacionCreateView.as_view(), name='ubicacion_create'),
    path('ubicacion/<int:pk>/', views.UbicacionDetailView.as_view(), name='ubicacion_detail'),
    path('ubicacion/<int:pk>/editar/', views.UbicacionUpdateView.as_view(), name='ubicacion_update'),
    path('ubicacion/<int:pk>/eliminar/', views.UbicacionDeleteView.as_view(), name='ubicacion_delete'),

    # URLs para GestorBar
    path('gestor-bar/', views.GestorBarListView.as_view(), name='gestor_bar_list'),
    path('gestor-bar/crear/', views.GestorBarCreateView.as_view(), name='gestor_bar_create'),
    path('gestor-bar/<int:pk>/', views.GestorBarDetailView.as_view(), name='gestor_bar_detail'),
    path('gestor-bar/<int:pk>/editar/', views.GestorBarUpdateView.as_view(), name='gestor_bar_update'),
    path('gestor-bar/<int:pk>/eliminar/', views.GestorBarDeleteView.as_view(), name='gestor_bar_delete'),
    path('bar/<int:pk>/', views.DetalleBarView.as_view(), name='detalle_bar'),
    
    # URLs para gestión de bebidas
    path('gestion-bebidas/', views.gestion_bebidas, name='gestion_bebidas'),
    path('gestion-bebidas/nueva/', views.crear_bebida_bar, name='crear_bebida_bar'),
    path('gestion-bebidas/<int:pk>/editar/', views.editar_bebida_bar, name='editar_bebida_bar'),
    path('gestion-bebidas/<int:pk>/eliminar/', views.eliminar_bebida_bar, name='eliminar_bebida_bar'),
    
]
