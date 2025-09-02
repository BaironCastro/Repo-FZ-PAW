from django.contrib import admin
from django.utils.html import format_html
from .models import TipoMusica, Localidad, Ubicacion, GestorBar

@admin.register(TipoMusica)
class TipoMusicaAdmin(admin.ModelAdmin):
    list_display = ('tipo',)
    search_fields = ('tipo',)

@admin.register(Localidad)
class LocalidadAdmin(admin.ModelAdmin):
    list_display = ('ciudad', 'localidad')
    search_fields = ('ciudad', 'localidad')

@admin.register(Ubicacion)
class UbicacionAdmin(admin.ModelAdmin):
    list_display = ('direccion', 'localidad', 'bar')
    search_fields = ('direccion',)

@admin.register(GestorBar)
class GestorBarAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_bar', 'horario_bar', 'saldo', 'tipo_musica', 'imagen_bar', 'ver_imagen')
    search_fields = ('nombre_bar',)

    def ver_imagen(self, obj):
        if obj.imagen_bar:
            return format_html('<img src="{}" width="50" height="50" />', obj.imagen_bar.url)
        return 'No hay imagen'
    ver_imagen.short_description = 'Imagen'
