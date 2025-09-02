from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from accounts.models import Usuario, Reservador
from bars.models import GestorBar, TipoMusica, Localidad, Ubicacion
from events.models import CategoriaEvento, Evento
from reservations.models import TipoReserva, Reserva
from payments.models import MetodoPago, Pago
from .serializers import (
    UsuarioSerializer, ReservadorSerializer, GestorBarSerializer,
    TipoMusicaSerializer, LocalidadSerializer, UbicacionSerializer,
    CategoriaEventoSerializer, EventoSerializer,
    TipoReservaSerializer, ReservaSerializer, MetodoPagoSerializer, PagoSerializer
)

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated]

class ReservadorViewSet(viewsets.ModelViewSet):
    queryset = Reservador.objects.all()
    serializer_class = ReservadorSerializer
    permission_classes = [IsAuthenticated]

class GestorBarViewSet(viewsets.ModelViewSet):
    queryset = GestorBar.objects.all()
    serializer_class = GestorBarSerializer
    permission_classes = [IsAuthenticated]

class TipoMusicaViewSet(viewsets.ModelViewSet):
    queryset = TipoMusica.objects.all()
    serializer_class = TipoMusicaSerializer
    permission_classes = [IsAuthenticated]

class LocalidadViewSet(viewsets.ModelViewSet):
    queryset = Localidad.objects.all()
    serializer_class = LocalidadSerializer
    permission_classes = [IsAuthenticated]

class UbicacionViewSet(viewsets.ModelViewSet):
    queryset = Ubicacion.objects.all()
    serializer_class = UbicacionSerializer
    permission_classes = [IsAuthenticated]

class CategoriaEventoViewSet(viewsets.ModelViewSet):
    queryset = CategoriaEvento.objects.all()
    serializer_class = CategoriaEventoSerializer
    permission_classes = [IsAuthenticated]

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer
    permission_classes = [IsAuthenticated]

class TipoReservaViewSet(viewsets.ModelViewSet):
    queryset = TipoReserva.objects.all()
    serializer_class = TipoReservaSerializer
    permission_classes = [IsAuthenticated]

class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer
    permission_classes = [IsAuthenticated]

class MetodoPagoViewSet(viewsets.ModelViewSet):
    queryset = MetodoPago.objects.all()
    serializer_class = MetodoPagoSerializer
    permission_classes = [IsAuthenticated]

class PagoViewSet(viewsets.ModelViewSet):
    queryset = Pago.objects.all()
    serializer_class = PagoSerializer
    permission_classes = [IsAuthenticated]
