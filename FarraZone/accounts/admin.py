from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario, Reservador
from bars.models import GestorBar
from django.db.models import OuterRef, Exists


class TipoUsuarioListFilter(admin.SimpleListFilter):
    title = 'Tipo de Usuario'
    parameter_name = 'tipo_usuario'

    def lookups(self, request, model_admin):
        return (
            ('reservador', 'Reservador'),
            ('gestor', 'Gestor de Bar'),
            ('superadmin', 'Superadmin'),
            ('sin_perfil', 'Sin perfil'),
        )

    def queryset(self, request, queryset):
        if self.value() == 'reservador':
            return queryset.filter(reservador__isnull=False)
        if self.value() == 'gestor':
            return queryset.filter(gestorbar__isnull=False)
        if self.value() == 'superadmin':
            return queryset.filter(is_superadmin=True)
        if self.value() == 'sin_perfil':
            return queryset.filter(
                reservador__isnull=True,
                gestorbar__isnull=True,
                is_superadmin=False
            )
        return queryset

class UsuarioAdmin(UserAdmin):
    list_display = ('email', 'nombre', 'apellido', 'username', 'tipo_usuario', 'ultimo_login', 'fecha_registro', 'is_active')
    list_display_links = ('email', 'nombre', 'apellido')
    readonly_fields = ('ultimo_login', 'fecha_registro')
    ordering = ('-fecha_registro',)
    actions = ['convertir_a_reservador', 'convertir_a_gestor', 'convertir_a_superadmin']

    def convertir_a_reservador(self, request, queryset):
        for usuario in queryset:
            if not hasattr(usuario, 'reservador'):
                Reservador.objects.create(usuario=usuario)
        self.message_user(request, f'Se convirtieron {queryset.count()} usuarios a reservadores.')
    convertir_a_reservador.short_description = 'Convertir seleccionados a Reservadores'

    def convertir_a_gestor(self, request, queryset):
        for usuario in queryset:
            if not hasattr(usuario, 'gestorbar'):
                GestorBar.objects.create(usuario=usuario)
        self.message_user(request, f'Se convirtieron {queryset.count()} usuarios a Gestores de Bar.')
    convertir_a_gestor.short_description = 'Convertir seleccionados a Gestores de Bar'

    def convertir_a_superadmin(self, request, queryset):
        queryset.update(is_superadmin=True)
        self.message_user(request, f'Se convirtieron {queryset.count()} usuarios a Superadmins.')
    convertir_a_superadmin.short_description = 'Convertir seleccionados a Superadmins'
    
    filter_horizontal = ()
    list_filter = ('is_admin', 'is_staff', 'is_active', TipoUsuarioListFilter)
    
    fieldsets = (
        (None, {'fields': ('email', 'username', 'password')}),
        ('Información personal', {'fields': ('nombre', 'apellido', 'telefono')}),
        ('Permisos', {'fields': ('is_admin', 'is_staff', 'is_active', 'is_superadmin')}),
        ('Fechas importantes', {'fields': ('ultimo_login', 'fecha_registro')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'username', 'nombre', 'apellido', 'password1', 'password2'),
        }),
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(
            es_reservador=Exists(Reservador.objects.filter(usuario=OuterRef('pk'))),
            es_gestor=Exists(GestorBar.objects.filter(usuario=OuterRef('pk')))
        )

    def tipo_usuario(self, obj):
        if obj.es_reservador:
            return 'Reservador'
        elif obj.es_gestor:
            return 'Gestor de Bar'
        return 'Sin perfil'
    tipo_usuario.short_description = 'Tipo de Usuario'

    def get_list_display(self, request):
        return self.list_display

    def get_list_filter(self, request):
        return self.list_filter
    

@admin.register(Reservador)
class ReservadorAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'fecha_nacimiento', 'genero', 'tipo_documento', 'documento')
    search_fields = ('usuario__nombre', 'usuario__apellido', 'documento')
    list_filter = ('genero', 'tipo_documento')
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('usuario')
    
    def get_genero_display(self, obj):
        return obj.get_genero_display()
    get_genero_display.short_description = 'Género'
    
    def get_tipo_documento_display(self, obj):
        return obj.get_tipo_documento_display()
    get_tipo_documento_display.short_description = 'Tipo de Documento'

admin.site.register(Usuario, UsuarioAdmin)
