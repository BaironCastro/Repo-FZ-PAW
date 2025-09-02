from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UsuarioViewSet, ReservadorViewSet, GestorBarViewSet,
    TipoMusicaViewSet, LocalidadViewSet, UbicacionViewSet,
    CategoriaEventoViewSet, EventoViewSet,
    TipoReservaViewSet, ReservaViewSet, MetodoPagoViewSet, PagoViewSet
)

router = DefaultRouter()

# Registrar los ViewSets
router.register(r'usuarios', UsuarioViewSet)
router.register(r'reservadores', ReservadorViewSet)
router.register(r'gestores-bar', GestorBarViewSet)
router.register(r'tipo-musica', TipoMusicaViewSet)
router.register(r'localidades', LocalidadViewSet)
router.register(r'ubicaciones', UbicacionViewSet)
router.register(r'categoria-evento', CategoriaEventoViewSet)
router.register(r'eventos', EventoViewSet)
router.register(r'tipo-reserva', TipoReservaViewSet)
router.register(r'reservas', ReservaViewSet)
router.register(r'metodo-pago', MetodoPagoViewSet)
router.register(r'pagos', PagoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
