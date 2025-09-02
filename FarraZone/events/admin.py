from django.contrib import admin
from .models import CategoriaEvento, Evento

@admin.register(CategoriaEvento)
class CategoriaEventoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre',)

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'bar', 'fecha_inicio', 'fecha_fin', 'estado', 'capacidad', 'precio_entrada')
    list_filter = ('estado', 'categoria', 'bar')
    search_fields = ('nombre', 'descripcion')
    date_hierarchy = 'fecha_inicio'
    ordering = ('-fecha_inicio',)
