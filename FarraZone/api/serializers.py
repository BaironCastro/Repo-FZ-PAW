from rest_framework import serializers
from accounts.models import Usuario, Reservador
from bars.models import GestorBar, TipoMusica, Localidad, Ubicacion
from events.models import CategoriaEvento, Evento
from reservations.models import TipoReserva, Reserva
from payments.models import MetodoPago, Pago

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'

class ReservadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservador
        fields = '__all__'

class GestorBarSerializer(serializers.ModelSerializer):
    class Meta:
        model = GestorBar
        fields = '__all__'

class TipoMusicaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoMusica
        fields = '__all__'

class LocalidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Localidad
        fields = '__all__'

class UbicacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ubicacion
        fields = '__all__'

class CategoriaEventoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaEvento
        fields = '__all__'

class EventoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evento
        fields = '__all__'

class TipoReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoReserva
        fields = '__all__'

class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'

class MetodoPagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = MetodoPago
        fields = '__all__'

class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = '__all__'
