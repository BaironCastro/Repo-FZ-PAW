from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    
    #reservador
    path('login-reservador/', views.CustomLoginView.as_view(), name='login_reservador'),
    path('registro-usuario-reservador/', views.registro_usuario_reservador, name='registro_usuario_reservador'),
    path('creacion-cuenta-reservador/', views.creacion_cuenta_reservador, name='creacion_cuenta_reservador'),
    path('registro-datos-reservador/', views.ReservadorFormView.as_view(), name='registro_reservador'),
    path('editar-perfil-reservador/', views.editar_perfil_reservador, name='editar_perfil_reservador'),
    path('logout-reservador/', views.logout_view_reservador, name='logout_reservador'),
    path('abandonar-registro-reservador/', views.abandonar_registro_reservador, name='abandonar_registro_reservador'),
    
    #gestorBar
    path('login-gestorbar/', views.CustomLoginView.as_view(), name='login_gestorbar'),
    path('registro-usuario-gestorbar/', views.RegistroUsuarioGestorBarView.as_view(), name='registro_usuario_gestorBar'),
    path('creacion-cuenta-gestorbar/', views.creacion_cuenta_gestorbar, name='creacion_cuenta_gestorbar'),
    path('registro-gestorbar/', views.GestorBarFormView.as_view(), name='registro_gestorbar'),
    path('editar-perfil-gestor/', views.editar_perfil_gestor, name='editar_perfil_gestor'),
    path('logout-gestorbar/', views.logout_view_gestorbar, name='logout_gestorbar'),
    path('abandonar-registro-gestorbar/', views.abandonar_registro_gestorbar, name='abandonar_registro_gestorbar'),
]
