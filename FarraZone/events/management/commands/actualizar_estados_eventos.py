from django.core.management.base import BaseCommand
from django.utils import timezone
from events.models import Evento

class Command(BaseCommand):
    help = 'Actualiza el estado de los eventos que ya finalizaron'

    def handle(self, *args, **options):
        eventos_activos = Evento.objects.filter(estado='ACTIVO')
        ahora = timezone.now()
        
        for evento in eventos_activos:
            if evento.fecha_fin < ahora:
                evento.estado = 'FINALIZADO'
                evento.save(update_fields=['estado'])
                self.stdout.write(f'Evento {evento.nombre} marcado como finalizado')