from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth.models import User
from accounts.models import Usuario
from datetime import timedelta

class Command(BaseCommand):
    help = 'Elimina usuarios que no han completado su registro'

    def handle(self, *args, **options):
        # Eliminar usuarios que no han completado el registro y tienen más de 24 horas
        tiempo_limite = timezone.now() - timedelta(hours=24)
        
        # Obtener usuarios que no tienen perfil completo
        usuarios_inactivos = User.objects.filter(
            usuario__reservador__isnull=True,
            usuario__gestorbar__isnull=True,
            date_joined__lt=tiempo_limite
        )
        
        for usuario in usuarios_inactivos:
            try:
                # Eliminar el usuario y su perfil
                usuario.usuario.delete()
                usuario.delete()
                self.stdout.write(
                    self.style.SUCCESS(f'Usuario {usuario.username} eliminado por inactividad')
                )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Error al eliminar usuario {usuario.username}: {str(e)}')
                )
