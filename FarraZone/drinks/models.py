from django.db import models
from bars.models import GestorBar

"""
Modelos relacionados con el catálogo de bebidas
"""     
#Modelos de bebidas

class TipoBebida(models.Model):
    nombre = models.CharField(max_length=100, db_index=True)
    
    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = 'Tipo de Bebida'
        verbose_name_plural = 'Tipos de Bebida'

class Marca(models.Model):
    nombre = models.CharField(max_length=100)
    activo = models.BooleanField(default=True, db_index=True)
    tipo_bebida = models.ForeignKey(TipoBebida, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} ({self.tipo_bebida.nombre})"

    class Meta:
        verbose_name = 'Marca'
        verbose_name_plural = 'Marcas'
     
class BebidaBar(models.Model):
    bar = models.ForeignKey(GestorBar, on_delete=models.CASCADE, db_index=True)
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE, db_index=True)
    mililitros = models.IntegerField()
    cantidad_botella = models.IntegerField(default=1)
    descripcion = models.TextField(blank=True)
    imagen = models.ImageField(upload_to='drinks_images/', blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2, db_index=True)
    disponibilidad = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.marca.nombre} {self.mililitros}ml en {self.bar.nombre_bar} a ${self.precio}"

    class Meta:
        verbose_name = 'Bebida del Bar'
        verbose_name_plural = 'Bebidas del Bar'