from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import FileExtensionValidator
import os
from django.dispatch import receiver
from django.db.models.signals import pre_save
from django.conf import settings
from django.core.files.storage import default_storage


User = get_user_model()

"""
Modelos relacionados con la gestión de bares
"""
#modelos del bar

def renombrar_imagen_bar(instance, filename):
    """Genera un nombre de archivo basado en el nombre del bar"""
    nombre_bar = instance.nombre_bar.lower()
    nombre_bar = nombre_bar.replace(' ', '_')
    nombre_bar = ''.join(c if c.isalnum() or c == '_' else '_' for c in nombre_bar)
    extension = filename.split('.')[-1]
    return f'bar_images/{nombre_bar}.{extension}'

class TipoMusica(models.Model):
    tipo = models.CharField(max_length=50)
    
    def __str__(self):
        return self.tipo

    class Meta:
        verbose_name = 'Tipo de Música'
        verbose_name_plural = 'Tipos de Música'

class Localidad(models.Model):
    ciudad = models.CharField(max_length=50)
    localidad = models.CharField(max_length=100, db_index=True)
    
    def __str__(self):
        return self.localidad

class Ubicacion(models.Model):
    direccion = models.CharField(max_length=100)
    localidad = models.ForeignKey(Localidad, on_delete=models.CASCADE)
    bar = models.OneToOneField('GestorBar', on_delete=models.CASCADE)
    
    def __str__(self):
        return self.direccion
    
class GestorBar(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    nombre_bar = models.CharField(max_length=100, db_index=True)
    pagina_web = models.URLField(blank=True, null=True)
    imagen_bar = models.ImageField(upload_to=renombrar_imagen_bar, blank=True, null=True, validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png'])])
    valor_cover = models.DecimalField(max_digits=10, decimal_places=2)
    descripcion = models.TextField(blank=True)
    codigo_vestimenta = models.CharField(max_length=20)
    horario_bar = models.CharField(max_length=40)
    NIT = models.CharField(max_length=15, unique=True)
    saldo = models.IntegerField(default=0)
    tipo_musica = models.ForeignKey(TipoMusica, on_delete=models.CASCADE, related_name='gestores_bar')
    
    def __str__(self):
        return self.nombre_bar
    
    class Meta:
        verbose_name = 'Gestor de Bar'
        verbose_name_plural = 'Gestores de Bar'
        
# Señal para eliminar la imagen anterior al actualizar la imagen del gestor de bar
@receiver(pre_save, sender=GestorBar)
def delete_old_image_on_change(sender, instance, **kwargs):
    if instance.pk:
        try:
            old_instance = sender.objects.get(pk=instance.pk)
            old_image = old_instance.imagen_bar
            if old_image and old_image.name:
                # Verificamos si la imagen ha cambiado
                if old_image.name != instance.imagen_bar.name:
                    # Construimos la ruta completa de la imagen anterior
                    old_image_path = os.path.join(settings.MEDIA_ROOT, old_image.name)
                    # Eliminamos la imagen anterior si existe
                    if os.path.exists(old_image_path):
                        os.remove(old_image_path)
        except sender.DoesNotExist:
            pass
        except Exception as e:
            print(f"Error al eliminar la imagen anterior: {str(e)}")
    

