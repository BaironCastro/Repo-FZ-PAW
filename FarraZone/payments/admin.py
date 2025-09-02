from django.contrib import admin
from .models import MetodoPago, Pago

@admin.register(MetodoPago)
class MetodoPagoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'activo', 'es_online')
    list_filter = ('activo', 'es_online')
    search_fields = ('nombre',)
    readonly_fields = ('configuracion',)

@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ('id', 'monto', 'moneda', 'metodo_pago', 'get_status_display', 'fecha_creacion')
    list_filter = ('status', 'metodo_pago', 'moneda')
    search_fields = (
        'reserva__id', 
        'reserva__reservador__usuario__first_name',
        'reserva__reservador__usuario__last_name',
        'payment_id',
        'preference_id'
    )
    date_hierarchy = 'fecha_creacion'
    ordering = ('-fecha_creacion',)
    readonly_fields = (
        'fecha_creacion',
        'fecha_actualizacion',
        'fecha_aprobacion',
        'metadata',
        'payment_id',
        'preference_id',
        'status_detail'
    )
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('reserva', 'metodo_pago', 'monto', 'moneda')
        }),
        ('Estado del Pago', {
            'fields': ('status', 'status_detail', 'fecha_aprobacion')
        }),
        ('Datos Técnicos', {
            'classes': ('collapse',),
            'fields': ('payment_id', 'preference_id', 'metadata')
        }),
        ('Auditoría', {
            'classes': ('collapse',),
            'fields': ('fecha_creacion', 'fecha_actualizacion')
        }),
    )
