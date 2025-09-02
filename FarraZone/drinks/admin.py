from django.contrib import admin
from .models import TipoBebida, Marca, BebidaBar

# Personalización de la administración de TipoBebida
@admin.register(TipoBebida)
class TipoBebidaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)
    ordering = ('nombre',)
    list_per_page = 20

# Personalización de la administración de Marca
@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo_bebida', 'activo')
    list_filter = ('activo', 'tipo_bebida')
    search_fields = ('nombre',)
    ordering = ('nombre',)
    list_per_page = 20

# Personalización de la administración de BebidaBar
@admin.register(BebidaBar)
class BebidaBarAdmin(admin.ModelAdmin):
    list_display = ('marca', 'bar', 'mililitros', 'cantidad_botella', 'precio', 'disponibilidad')
    list_filter = ('disponibilidad', 'bar', 'marca__tipo_bebida')
    search_fields = ('bar__nombre_bar', 'marca__nombre')
    ordering = ('bar__nombre_bar', 'marca__nombre', 'mililitros', 'cantidad_botella')
    list_per_page = 20
    readonly_fields = ('created_at', 'updated_at')