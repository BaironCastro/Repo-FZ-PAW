from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings

def enviar_correo_reserva(reserva):
    """Envía un correo electrónico de confirmación de reserva"""
    if not settings.ENABLE_EMAILS:
        return
        
    subject = f'Confirmación de reserva en {reserva.bar.nombre_bar}'
    html_message = render_to_string('emails/reserva_confirmada.html', {
        'reserva': reserva,
    })
    plain_message = strip_tags(html_message)
    
    send_mail(
        subject=subject,
        message=plain_message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[reserva.reservador.email],
        html_message=html_message,
        fail_silently=True,
    )

def enviar_correo_actualizacion_reserva(reserva):
    """Envía un correo electrónico de actualización de reserva"""
    if not settings.ENABLE_EMAILS:
        return
        
    subject = f'Actualización de tu reserva en {reserva.bar.nombre_bar}'
    html_message = render_to_string('emails/reserva_actualizada.html', {
        'reserva': reserva,
    })
    plain_message = strip_tags(html_message)
    
    send_mail(
        subject=subject,
        message=plain_message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[reserva.reservador.email],
        html_message=html_message,
        fail_silently=True,
    )

def enviar_correo_cancelacion_reserva(reserva):
    """Envía un correo electrónico de cancelación de reserva"""
    if not settings.ENABLE_EMAILS:
        return
        
    subject = f'Cancelación de tu reserva en {reserva.bar.nombre_bar}'
    html_message = render_to_string('emails/reserva_cancelada.html', {
        'reserva': reserva,
    })
    plain_message = strip_tags(html_message)
    
    send_mail(
        subject=subject,
        message=plain_message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[reserva.reservador.email],
        html_message=html_message,
        fail_silently=True,
    )
