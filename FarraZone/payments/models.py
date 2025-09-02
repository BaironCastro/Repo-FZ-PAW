from django.db import models
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.db.models.signals import post_save
from django.dispatch import receiver

User = get_user_model()

class MetodoPago(models.Model):
    TIPOS = [
        ('EFECTIVO', 'Efectivo'),
        ('PSE', 'PSE'),
        ('TARJETA', 'Tarjeta'),
        ('MERCADO_PAGO', 'Mercado Pago'),
    ]
    
    nombre = models.CharField(max_length=50, choices=TIPOS)
    activo = models.BooleanField(default=True)
    es_online = models.BooleanField(default=False)
    configuracion = models.JSONField(blank=True, null=True)  # Para credenciales MP
    
    class Meta:
        verbose_name = "Método de pago"
        verbose_name_plural = "Métodos de pago"
    
    def __str__(self):
        return self.get_nombre_display()

class Pago(models.Model):
    ESTADOS_MP = [
        ('pending', 'Pendiente'),
        ('approved', 'Aprobado'),
        ('rejected', 'Rechazado'),
        ('cancelled', 'Cancelado'),
        ('in_process', 'En proceso'),
        ('refunded', 'Reembolsado'),
        ('charged_back', 'Contracargo'),
    ]

    # Relaciones
    reserva = models.OneToOneField(
        'reservations.Reserva',
        on_delete=models.PROTECT,
        related_name='pago'
    )
    metodo_pago = models.ForeignKey(
        MetodoPago,
        on_delete=models.PROTECT,
        related_name='pagos'
    )
    
    # Datos del pago
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    moneda = models.CharField(max_length=3, default='COP')
    
    # Datos de Mercado Pago
    preference_id = models.CharField(max_length=255, blank=True, null=True)
    payment_id = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=20, choices=ESTADOS_MP, default='pending')
    status_detail = models.CharField(max_length=50, blank=True, null=True)
    
    # Fechas
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    fecha_aprobacion = models.DateTimeField(blank=True, null=True)
    
    # Datos adicionales
    metadata = models.JSONField(default=dict, blank=True)
    
    class Meta:
        ordering = ['-fecha_creacion']
        verbose_name = "Pago"
        verbose_name_plural = "Pagos"
    
    def __str__(self):
        return f"Pago #{self.id} - {self.get_status_display()} - ${self.monto}"
    
    def clean(self):
        if self.monto <= 0:
            raise ValidationError({'monto': 'El monto debe ser mayor a 0'})
            
        if self.moneda not in ['COP', 'USD']:
            raise ValidationError({'moneda': 'Moneda no soportada. Use COP o USD'})
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    
    @property
    def esta_aprobado(self):
        return self.status == 'approved'
    
    @property
    def esta_pendiente(self):
        return self.status == 'pending'
    
    @property
    def puede_reembolsar(self):
        return self.esta_aprobado and not self.metadata.get('reembolsado', False)
    
    def actualizar_estado_mp(self, data_mp):
        """Actualiza el estado del pago según la respuesta de Mercado Pago"""
        self.status = data_mp.get('status', self.status)
        self.status_detail = data_mp.get('status_detail', self.status_detail)
        
        if self.esta_aprobado and not self.fecha_aprobacion:
            self.fecha_aprobacion = timezone.now()
        
        self.save(update_fields=['status', 'status_detail', 'fecha_aprobacion'])
        return self

@receiver(post_save, sender=Pago)
def actualizar_estado_reserva(sender, instance, created, **kwargs):
    """Actualiza el estado de la reserva cuando se aprueba un pago"""
    if instance.esta_aprobado and instance.reserva:
        instance.reserva.estado = 'ACTIVA'
        instance.reserva.save(update_fields=['estado'])

# Crear métodos de pago por defecto
def crear_metodos_pago(sender, **kwargs):
    metodos = [
        ('EFECTIVO', 'Efectivo', False),
        ('PSE', 'PSE', True),
        ('TARJETA', 'Tarjeta', True),
        ('MERCADO_PAGO', 'Mercado Pago', True),
    ]
    
    for codigo, nombre, es_online in metodos:
        MetodoPago.objects.get_or_create(
            nombre=codigo,
            defaults={
                'es_online': es_online,
                'activo': True
            }
        )

# Conectar la señal para crear métodos de pago por defecto
post_save.connect(crear_metodos_pago, sender=MetodoPago)
