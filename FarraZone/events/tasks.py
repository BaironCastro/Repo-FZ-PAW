from celery import shared_task
from django.utils import timezone
from .models import Evento

@shared_task
def actualizar_estados_eventos():
    actualizados = Evento.objects.filter(
        estado='ACTIVO',
        fecha_fin__lt=timezone.now()
    ).update(estado='FINALIZADO')
    return f"Eventos actualizados: {actualizados}"