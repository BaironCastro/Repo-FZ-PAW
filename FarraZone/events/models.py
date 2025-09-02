from django.db import models
from django.contrib.auth import get_user_model
from bars.models import GestorBar
from django.utils import timezone
from django.core.validators import FileExtensionValidator
import os
from django.dispatch import receiver
from django.db.models.signals import pre_save
from django.conf import settings
from django.core.files.storage import default_storage

User = get_user_model()

def renombrar_imagen_evento(instance, filename):
    # Obtener la extensión del archivo
    ext = filename.split('.')[-1]
    # Crear un nombre seguro para el archivo
    nombre_evento = instance.nombre.replace(' ', '_').lower()[:50]  # Limita a 50 caracteres
    nombre_bar = instance.bar.nombre_bar.replace(' ', '_').lower()[:30]  # Limita a 30 caracteres
    timestamp = timezone.now().strftime("%Y%m%d_%H%M%S")
    # Formato: eventos/nombre_bar/nombre_evento_timestamp.ext
    return f"eventos/{nombre_bar}/{nombre_evento}_{timestamp}.{ext}"

class CategoriaEvento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    
    def __str__(self):
        return self.nombre

class Evento(models.Model):
    ESTADOS = [
        ('ACTIVO', 'Activo'),
        ('FINALIZADO', 'Finalizado'),
        ('CANCELADO', 'Cancelado')
    ]

    nombre = models.CharField(max_length=255)
    descripcion = models.TextField()
    fecha_inicio = models.DateTimeField()
    fecha_fin = models.DateTimeField()
    capacidad = models.IntegerField()
    precio_entrada = models.DecimalField(max_digits=10, decimal_places=2)
    imagen_evento = models.ImageField(upload_to=renombrar_imagen_evento, blank=True, null=True, validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png'])])
    estado = models.CharField(max_length=20, choices=ESTADOS, default='ACTIVO')
    categoria = models.ForeignKey(CategoriaEvento, on_delete=models.CASCADE, related_name='eventos')
    bar = models.ForeignKey('bars.GestorBar', on_delete=models.CASCADE, related_name='eventos')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.nombre} - {self.bar.nombre_bar}"
    
    def actualizar_estado(self):
        """Actualiza el estado del evento basado en la fecha de finalización"""
        if self.fecha_fin < timezone.now() and self.estado == 'ACTIVO':
            self.estado = 'FINALIZADO'
            self.save(update_fields=['estado'])

@receiver(models.signals.pre_save, sender=Evento)
def auto_delete_file_on_change(sender, instance, **kwargs):
    """
    Elimina archivos antiguos cuando se actualiza el campo de imagen
    """
    if not instance.pk:
        return False

    try:
        old_file = Evento.objects.get(pk=instance.pk).imagen_evento
    except Evento.DoesNotExist:
        return False

    new_file = instance.imagen_evento
    if old_file and old_file != new_file:
        if os.path.isfile(old_file.path):
            os.remove(old_file.path)
