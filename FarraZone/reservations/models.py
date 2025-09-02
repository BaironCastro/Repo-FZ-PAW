from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.core.exceptions import ValidationError
from drinks.models import BebidaBar

User = get_user_model()

class TipoReserva(models.Model):
    NOMBRES = [
        ('RESERVA EN GRUPO', 'Reserva en grupo'),
        ('EVENTO RESERVA', 'Evento reserva')
    ]

    nombre = models.CharField(max_length=100, choices=NOMBRES)
    descripcion = models.TextField()

    def __str__(self):
        return self.get_nombre_display()

class Reserva(models.Model):
    ESTADOS = [
        ('ACTIVA', 'Activa'),
        ('CANCELADA', 'Cancelada'),
        ('PENDIENTE_POR_PAGO', 'Pendiente por Pago'),
        ('POR PAGAR', 'Por Pagar'),
        ('RECHAZADA', 'Rechazada'),
        ('ASISTIO', 'Asistió'),
        ('NO_ASISTIO', 'No Asistió')
    ]

    cantidad_sillas = models.IntegerField(default=1)
    dia_reserva = models.DateTimeField()
    estado = models.CharField(max_length=100, choices=ESTADOS, default='ACTIVA')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    bar = models.ForeignKey('bars.GestorBar', on_delete=models.CASCADE)
    reservador = models.ForeignKey('accounts.Reservador', on_delete=models.CASCADE)
    tipo_reserva = models.ForeignKey(TipoReserva, on_delete=models.CASCADE)
    sugerencias = models.TextField(blank=True, null=True, help_text="Sugerencias o comentarios adicionales para la reserva")
    evento = models.ForeignKey('events.Evento', on_delete=models.SET_NULL, null=True, blank=True)
    monto_reserva = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text="Monto original de la reserva sin incluir comisiones")

    def __str__(self):
        return f"Reserva #{self.id} - {self.reservador.usuario.nombre} {self.reservador.usuario.apellido}"
    
    @property
    def total_cover(self):
        """Calcula el total del cover"""
        return self.cantidad_sillas * (self.bar.valor_cover if hasattr(self.bar, 'valor_cover') else 0)
        
    @property
    def total_entrada(self):
        """Calcula el total de la entrada al evento"""
        if hasattr(self, 'evento') and self.evento:
            return self.cantidad_sillas * (self.evento.precio_entrada if hasattr(self.evento, 'precio_entrada') else 0)
        return 0

    @property
    def total_bebidas(self):
        """Calcula el total de las bebidas"""
        return sum(bebida.subtotal for bebida in self.bebidas_reserva.all())

    @property
    def total_a_pagar(self):
        """Calcula el total a pagar (cover + bebidas)"""
        return self.total_cover + self.total_bebidas

    def tiene_pago_aprobado(self):
        """Verifica si tiene un pago aprobado"""
        return hasattr(self, 'pago') and self.pago.esta_aprobado

    def get_estado_pago(self):
        """Obtiene el estado del pago si existe"""
        return getattr(self, 'pago', {}).get_estado_display() if hasattr(self, 'pago') else 'No pagado'
    
    def clean(self):
        # Validar que la cantidad de sillas sea mayor a 0
        if self.cantidad_sillas <= 0:
            raise ValidationError({
                'cantidad_sillas': 'La cantidad de sillas debe ser mayor a 0'
            })
            
        # Validar que la fecha de reserva sea futura
        if self.dia_reserva and self.dia_reserva <= timezone.now():
            raise ValidationError({
                'dia_reserva': 'La fecha de reserva debe ser futura'
            })

    def cancelar(self):
        """
        Cancela la reserva y acredita el monto al saldo del reservador si está en estado ACTIVA
        """
        if self.estado != 'ACTIVA':
            raise ValueError('Solo se pueden cancelar reservas en estado ACTIVA')
        
        # Calcular el monto a acreditar (usando monto_reserva si está definido, de lo contrario usar total_a_pagar)
        monto_acreditar = self.monto_reserva if self.monto_reserva > 0 else self.total_a_pagar
        
        # Actualizar el saldo del reservador
        self.reservador.saldo += monto_acreditar
        self.reservador.save()
        
        # Actualizar el estado de la reserva
        self.estado = 'CANCELADA'
        self.save()
        
        return True

    def save(self, *args, **kwargs):
        """
        Sobrescribe el método save para incluir validaciones y asegurar que el monto_reserva esté actualizado
        """
        is_new = self.pk is None
        
        # Primero guardamos para obtener un ID
        super().save(*args, **kwargs)
        
        # Si es una reserva existente y el monto no ha sido establecido, actualizarlo
        if not is_new and self.monto_reserva == 0:
            self.monto_reserva = self.total_a_pagar
            # Guardar nuevamente solo si necesitamos actualizar el monto
            super().save(update_fields=['monto_reserva'])
            
        # Ejecutar validaciones después de asegurarnos de que el objeto existe
        if not is_new:
            self.full_clean()
   
    
# Relacion entre Reserva y Bebida
class ReservaBebida(models.Model):
    reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE, related_name='bebidas_reserva')
    bebida = models.ForeignKey(BebidaBar, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.reserva} - {self.bebida} - {self.cantidad}"
    
