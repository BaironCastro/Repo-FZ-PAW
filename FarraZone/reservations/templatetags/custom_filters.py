from django import template
from decimal import Decimal
from django.utils import timezone
from datetime import datetime
import locale

register = template.Library()


@register.filter(name='mul')
def multiply(value, arg):
    """Multiplica el valor por el argumento."""
    try:
        return Decimal(str(value)) * Decimal(str(arg))
    except (ValueError, TypeError):
        return 0


@register.filter(name='sum_attr')
def sum_attr(queryset, attr):
    """
    Suma el atributo especificado de todos los objetos en el queryset.

    Args:
        queryset: Un queryset o lista de objetos
        attr (str): Nombre del atributo a sumar

    Returns:
        La suma de los valores del atributo especificado
    """
    try:
        return sum(getattr(item, attr, 0) for item in queryset)
    except (TypeError, AttributeError):
        return 0


@register.filter(name='format_date')
def format_date(value):
    """
    Formatea una fecha en formato 'Día, DD Mes YYYY'
    Ejemplo: Sábado, 16 Agosto 2025
    """
    if not value:
        return ""

    # Configurar el locale a español
    try:
        locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')
    except:
        try:
            locale.setlocale(locale.LC_TIME, 'es_ES')
        except:
            pass

    # Si es un string, convertirlo a datetime
    if isinstance(value, str):
        try:
            # Intentar con el formato de la base de datos
            value = datetime.strptime(value, '%Y-%m-%d')
        except ValueError:
            try:
                # Intentar con formato ISO
                value = datetime.fromisoformat(value.replace('Z', '+00:00'))
            except (ValueError, TypeError):
                return value

    # Formatear la fecha
    return value.strftime('%A, %d %B %Y').title()


@register.filter(name='format_time')
def format_time(value):
    """
    Formatea una hora en formato 'HH:MM AM/PM'
    Ejemplo: 09:25 PM
    """
    if not value:
        return ""

    # Si es un string, convertirlo a time
    if isinstance(value, str):
        try:
            # Intentar con formato HH:MM:SS
            value = datetime.strptime(value, '%H:%M:%S').time()
        except ValueError:
            try:
                # Intentar con formato HH:MM
                value = datetime.strptime(value, '%H:%M').time()
            except (ValueError, TypeError):
                return value

    # Formatear la hora
    return value.strftime('%I:%M %p').lstrip('0').lower()


@register.filter(name='format_datetime')
def format_datetime(value):
    """
    Combina format_date y format_time en un solo campo
    """
    if not value:
        return ""

    # Si es un string, intentar convertirlo a datetime
    if isinstance(value, str):
        try:
            value = datetime.fromisoformat(value.replace('Z', '+00:00'))
        except (ValueError, TypeError):
            return value

    # Si es un objeto datetime, asegurarse de que tenga zona horaria
    if hasattr(value, 'tzinfo') and value.tzinfo is None:
        value = timezone.make_aware(value)

    # Convertir a la zona horaria local
    local_dt = timezone.localtime(value)

    # Formatear fecha y hora
    date_str = format_date(local_dt)
    time_str = format_time(local_dt.time())

    return f"{date_str} {time_str}"
