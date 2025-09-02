from django.urls import path
from . import views
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import include 

app_name = 'core'

urlpatterns = [
    path('', views.homepage, name='homepage_reservador'),
    path('gestorBar/', views.homepage_gestorBar, name='homepage_gestorBar'),
    path('gestorBar/login/', views.login_gestorBar, name='login_gestorBar'),
    path('reservador/home/', login_required(views.reservador_home), name='reservador_home'),
    path('reservador/filtros/', login_required(views.filtros_reservador), name='filtros_reservador'),
    path('gestor/home/', login_required(views.gestor_home), name='gestor_home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    
    # Soporte y FAQ
    path('soporte-faq/', login_required(views.soporte_faq), name='soporte_faq'),
    
    # URLs de las aplicaciones
    path('drinks/', include('drinks.urls', namespace='drinks')),
    path('bars/', include('bars.urls', namespace='bars')),
]
