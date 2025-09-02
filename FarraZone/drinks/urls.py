from django.urls import path
from . import views
from django.contrib.auth.decorators import login_required
from django.urls import include


app_name = 'drinks'

urlpatterns = [
    # Catálogo de bebidas
    path('catalogo/', views.gestion_catalogo_bebidas, name='gestion_catalogo'),
    path('catalogo/tipos/', views.listar_tipos_bebida, name='listar_tipos'),
    path('catalogo/tipos/nuevo/', views.crear_tipo_bebida, name='crear_tipo'),
    path('catalogo/tipos/<int:pk>/editar/', views.editar_tipo_bebida, name='editar_tipo'),
    path('catalogo/tipos/<int:pk>/eliminar/', views.eliminar_tipo_bebida, name='eliminar_tipo'),
    
    # Catálogo de marcas
    path('catalogo/marcas/', views.listar_marcas, name='listar_marcas'),
    path('catalogo/marcas/nueva/', views.crear_marca, name='crear_marca'),
    path('catalogo/marcas/<int:pk>/editar/', views.editar_marca, name='editar_marca'),
    path('catalogo/marcas/<int:pk>/eliminar/', views.eliminar_marca, name='eliminar_marca'), 
    
    # Gestión de bebidas del bar
    path('bebidas/', login_required(views.gestion_bebidas), name='gestion_bebidas'),
    path('bebidas/nueva/', login_required(views.crear_bebida_bar), name='crear_bebida'),
    path('bebidas/<int:pk>/editar/', login_required(views.editar_bebida_bar), name='editar_bebida'),
    path('bebidas/<int:pk>/eliminar/', login_required(views.eliminar_bebida_bar), name='eliminar_bebida'),
    path('bebidas/<int:pk>/toggle-disponibilidad/', login_required(views.toggle_disponibilidad), name='toggle_disponibilidad'),
    path('marcas-por-tipo/<int:tipo_id>/', login_required(views.obtener_marcas_por_tipo), name='marcas_por_tipo'),
]