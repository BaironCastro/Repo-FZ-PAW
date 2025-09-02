from django.contrib import admin
from .models import TipoReserva, Reserva

@admin.register(TipoReserva)
class TipoReservaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre',)

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('id', 'reservador', 'bar', 'cantidad_sillas', 'dia_reserva', 'estado')
    list_filter = ('estado', 'tipo_reserva', 'bar')
    search_fields = ('reservador__nombre', 'reservador__apellido', 'bar__nombre_bar')
    date_hierarchy = 'dia_reserva'
    ordering = ('-dia_reserva',)
