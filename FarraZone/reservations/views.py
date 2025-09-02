from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect, Http404, HttpResponse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView, View
from django.db.models import Q, F, Case, When, Value, IntegerField, ExpressionWrapper, DurationField
from django.utils import timezone
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db import transaction
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView, View
from django.db.models import Q
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from .models import Reserva
from django.http import HttpResponseRedirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Count, Sum, F, Case, When, Value, IntegerField, ExpressionWrapper, DurationField
from django.utils.timezone import make_aware
from django.db.models.functions import Now, Coalesce, ExtractWeekDay, ExtractHour, ExtractDay, ExtractMonth, ExtractYear, TruncDate
from django.http import JsonResponse, HttpResponse, HttpResponseRedirect, Http404
from django.core.exceptions import ObjectDoesNotExist, PermissionDenied
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.views.decorators.http import require_http_methods, require_POST
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.template.loader import render_to_string
from django.conf import settings
from django.utils import timezone
from datetime import datetime, timedelta, date, time as datetime_time
import json
import pytz
from django.utils import timezone
from bars.models import GestorBar
from events.models import Evento
from .models import TipoReserva, Reserva, ReservaBebida
from .utils import enviar_correo_cancelacion_reserva
from drinks.models import BebidaBar
from .utils import enviar_correo_reserva, enviar_correo_actualizacion_reserva, enviar_correo_cancelacion_reserva

@login_required
def crear_reserva_bar(request, bar_id):
    bar = get_object_or_404(GestorBar, id=bar_id)
    
    # Handle GET request - show the reservation form
    if request.method == 'GET':
        # Get available reservation types
        tipos_reserva = TipoReserva.objects.all()
        
        # Get available drinks for this bar
        try:
            bebidas = BebidaBar.objects.filter(bar=bar, disponibilidad=True).select_related('marca', 'marca__tipo_bebida')
            bebidas_por_tipo = {}
            for bebida in bebidas:
                tipo_nombre = bebida.marca.tipo_bebida.nombre
                if tipo_nombre not in bebidas_por_tipo:
                    bebidas_por_tipo[tipo_nombre] = {
                        'tipo': bebida.marca.tipo_bebida,
                        'cantidad': 0,
                        'bebidas': []
                    }
                bebidas_por_tipo[tipo_nombre]['bebidas'].append(bebida)
                bebidas_por_tipo[tipo_nombre]['cantidad'] += 1
            
            # Sort drink types alphabetically
            bebidas_por_tipo = dict(sorted(bebidas_por_tipo.items()))
            
        except Exception as e:
            print(f"Error al obtener las bebidas del bar: {str(e)}")
            bebidas_por_tipo = {}
            messages.warning(request, "No se pudieron cargar las bebidas del bar")
        
        context = {
            'bar': bar,
            'tipo_objeto': 'bar',
            'tipos_reserva': tipos_reserva,
            'fecha_actual': timezone.now().date(),
            'bebidas_por_tipo': bebidas_por_tipo,
            'precio_cover': bar.valor_cover,
        }
        return render(request, 'reservador/crear_reserva.html', context)
    
    # Handle POST request - process the form submission
    elif request.method == 'POST':
        try:
            print("\n=== INICIO DE CREACIÓN DE RESERVA ===")
            print("Datos POST recibidos:", request.POST)
            
            # Verificar si es una solicitud AJAX
            is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
            
            # Obtener datos del formulario
            cantidad_personas = int(request.POST.get('cantidad_personas', 0))
            tipo_reserva_id = request.POST.get('tipo_reserva')
            
            # Obtener y validar la fecha y hora
            fecha_hora_completa = request.POST.get('fecha_hora_completa')
            
            try:
                # Parsear la fecha y hora ISO 8601
                from datetime import datetime as dt
                
                # Parsear la fecha y hora ISO 8601
                fecha_hora_reserva = dt.fromisoformat(fecha_hora_completa)
                
                # Hacer que la fecha/hora sea consciente de la zona horaria
                colombia_tz = pytz.timezone('America/Bogota')
                fecha_hora_reserva = colombia_tz.localize(fecha_hora_reserva)
                
                # Verificar que la fecha no sea en el pasado
                if fecha_hora_reserva < timezone.now().astimezone(colombia_tz):
                    error_msg = 'No puedes hacer una reserva en una fecha pasada'
                    messages.error(request, error_msg)
                    if is_ajax:
                        return JsonResponse({'success': False, 'error': error_msg}, status=400)
                    return redirect('reservations:crear_reserva_bar', bar_id=bar_id)
                    
                print(f"Fecha y hora de la reserva (local): {fecha_hora_reserva}")
                    
            except (ValueError, TypeError) as e:
                error_msg = f'Error al procesar la fecha y hora: {str(e)}'
                print(error_msg)
                messages.error(request, "Formato de fecha u hora inválido")
                if is_ajax:
                    return JsonResponse({'success': False, 'error': error_msg}, status=400)
                return redirect('reservations:crear_reserva_bar', bar_id=bar_id)
            
            sugerencias = request.POST.get('sugerencias', '')
            
            print(f"Cantidad personas: {cantidad_personas}, Tipo reserva ID: {tipo_reserva_id}") 
            
            # Validar campos requeridos
            if not cantidad_personas or not tipo_reserva_id:
                error_msg = 'Por favor completa todos los campos requeridos'
                print(f"Error de validación: {error_msg}")
                messages.error(request, error_msg)
                if is_ajax:
                    return JsonResponse({'success': False, 'error': error_msg}, status=400)
                return redirect('reservations:crear_reserva_bar', bar_id=bar_id)
            
            # Mostrar la fecha y hora de la reserva
            print(f"Fecha y hora de la reserva: {fecha_hora_reserva}")
            
            # Obtener el tipo de reserva para bares
            tipo_reserva = get_object_or_404(TipoReserva, nombre='RESERVA EN GRUPO')
            print(f"Tipo de reserva: {tipo_reserva}")
            
            # Procesar bebidas seleccionadas
            bebidas_ids = []
            
            try:
                # Primero intentamos obtener los IDs de bebidas directamente del POST
                if 'bebidas_ids[]' in request.POST:
                    bebidas_ids = request.POST.getlist('bebidas_ids[]')
                    print(f"Bebidas IDs desde array: {bebidas_ids}")
                else:
                    # Si no hay array, intentamos obtener el campo bebidas_ids
                    bebidas_json = request.POST.get('bebidas_ids', '[]')
                    print(f"Bebidas JSON: {bebidas_json}")
                    
                    if bebidas_json.strip() == '':
                        bebidas_data = []
                    elif bebidas_json.startswith('[') and bebidas_json.endswith(']'):
                        # Es un array JSON
                        bebidas_data = json.loads(bebidas_json)
                        if not isinstance(bebidas_data, list):
                            bebidas_data = [bebidas_data]
                    else:
                        # Es un solo ID o lista separada por comas
                        bebidas_data = [id_str.strip() for id_str in bebidas_json.split(',') if id_str.strip()]
                    
                    bebidas_ids = [str(item) for item in bebidas_data if str(item).strip() and str(item) != '[]']
                
                # Si aún no tenemos IDs, buscamos en los parámetros individuales de cantidad
                if not bebidas_ids:
                    bebidas_ids = [
                        k.split('_')[-1] for k in request.POST.keys() 
                        if k.startswith('cantidad_bebida_') and int(request.POST.get(k, 0)) > 0
                    ]
                
                print(f"Bebidas IDs finales: {bebidas_ids}")
                
            except Exception as e:
                error_msg = f'Error al procesar las bebidas seleccionadas: {str(e)}'
                print(f"Error al procesar bebidas: {str(e)}")
                messages.error(request, error_msg)
                if is_ajax:
                    return JsonResponse({'success': False, 'error': error_msg}, status=400)
                return redirect('reservations:crear_reserva_bar', bar_id=bar_id)
            
            # Crear la reserva
            try:
                print("Creando objeto Reserva...")
                # Crear la reserva con la fecha y hora ya validadas
                reserva = Reserva(
                    bar=bar,
                    reservador=request.user.reservador,
                    tipo_reserva=tipo_reserva,
                    dia_reserva=fecha_hora_reserva,  # Usamos el datetime completo
                    cantidad_sillas=cantidad_personas,
                    sugerencias=sugerencias,
                    estado='PENDIENTE_POR_PAGO',
                    fecha_creacion=timezone.now()
                )
                reserva.save()
                print(f"Reserva creada con ID: {reserva.id}")
                
                # Procesar cada bebida seleccionada
                bebidas_reserva = []
                total_botellas = 0
                total_bebidas = 0
                
                for bebida_id in bebidas_ids:
                    cantidad = int(request.POST.get(f'cantidad_bebida_{bebida_id}', 0))
                    if cantidad > 0:
                        bebida = get_object_or_404(BebidaBar, id=bebida_id, bar=bar)
                        subtotal = bebida.precio * cantidad
                        total_bebidas += subtotal
                        total_botellas += cantidad
                        
                        bebida_reserva = ReservaBebida(
                            reserva=reserva,
                            bebida=bebida,
                            cantidad=cantidad,
                            precio_unitario=bebida.precio,
                            subtotal=subtotal
                        )
                        bebidas_reserva.append(bebida_reserva)
                
                # Validar cantidad mínima de botellas
                minimo_requerido = get_minimo_botellas(cantidad_personas)
                if total_botellas < minimo_requerido:
                    reserva.delete()
                    error_msg = f'Para {cantidad_personas} personas, debes seleccionar al menos {minimo_requerido} botellas.'
                    print(f"Error de validación: {error_msg}")
                    messages.error(request, error_msg)
                    if is_ajax:
                        return JsonResponse({'success': False, 'error': error_msg}, status=400)
                    return redirect('reservations:crear_reserva_bar', bar_id=bar_id)
                
                # Guardar las bebidas de la reserva
                if bebidas_reserva:
                    ReservaBebida.objects.bulk_create(bebidas_reserva)
                
                # Calcular el total (cover + bebidas)
                from decimal import Decimal
                total_cover = Decimal(str(bar.valor_cover)) * Decimal(str(cantidad_personas))
                valor_total = float(total_cover) + float(total_bebidas)
                print(f"Total cover: {total_cover}, Total bebidas: {total_bebidas}, Total: {valor_total}")
                
                # Actualizar el monto_reserva de la reserva
                reserva.monto_reserva = Decimal(str(valor_total))
                reserva.save()
                
                # Crear un pago pendiente
                from payments.models import Pago, MetodoPago
                
                # Obtener o crear el método de pago por defecto
                try:
                    # Primero intentamos obtener un método de pago activo existente
                    # Usamos first() en lugar de get() para evitar el error de múltiples resultados
                    metodo_pago = MetodoPago.objects.filter(activo=True).first()
                    
                    # Si no hay métodos activos, creamos uno por defecto
                    if not metodo_pago:
                        metodo_pago = MetodoPago.objects.create(
                            nombre='EFECTIVO',
                            activo=True,
                            es_online=False
                        )
                except Exception as e:
                    # En caso de cualquier error, crear un método por defecto
                    metodo_pago = MetodoPago.objects.create(
                        nombre='EFECTIVO',
                        activo=True,
                        es_online=False
                    )
                
                # Crear el pago
                pago = Pago(
                    reserva=reserva,
                    monto=valor_total,
                    metodo_pago=metodo_pago,
                    status='pending',
                    status_detail='Pendiente de pago',
                    fecha_creacion=timezone.now(),
                    moneda='COP'  # Asegurando que se establezca la moneda
                )
                pago.save()
                print(f"Pago creado con ID: {pago.id}, Monto: {valor_total}")
                
                # Redirigir a la página de detalles de la reserva
                if is_ajax:
                    return JsonResponse({
                        'success': True, 
                        'redirect': reverse('reservations:reserva_detail', kwargs={'pk': reserva.id})
                    })
                
                messages.success(request, '¡Reserva creada exitosamente!')
                return redirect('reservations:reserva_detail', pk=reserva.id)
                
            except Exception as e:
                error_msg = f'Error al procesar la reserva: {str(e)}'
                print(f"Error al crear reserva: {str(e)}")
                messages.error(request, error_msg)
                if is_ajax:
                    return JsonResponse({'success': False, 'error': error_msg}, status=500)
                return redirect('reservations:crear_reserva_bar', bar_id=bar_id)
                
        except Exception as e:
            error_msg = f'Error inesperado: {str(e)}'
            print(f"Error inesperado: {str(e)}")
            messages.error(request, error_msg)
            if is_ajax:
                return JsonResponse({'success': False, 'error': error_msg}, status=500)
            return redirect('reservations:crear_reserva_bar', bar_id=bar_id)
    
    # Obtener todas las bebidas del bar agrupadas por tipo
    bebidas_por_tipo = {}
    bebidas = BebidaBar.objects.filter(bar=bar, disponibilidad=True).select_related('marca', 'marca__tipo_bebida')
    
    for bebida in bebidas:
        tipo_nombre = bebida.marca.tipo_bebida.nombre
        if tipo_nombre not in bebidas_por_tipo:
            bebidas_por_tipo[tipo_nombre] = {
                'tipo': bebida.marca.tipo_bebida,
                'cantidad': 0,
                'bebidas': []
            }
        bebidas_por_tipo[tipo_nombre]['bebidas'].append(bebida)
        bebidas_por_tipo[tipo_nombre]['cantidad'] += 1
    
    # Ordenar los tipos de bebida alfabéticamente
    bebidas_por_tipo = dict(sorted(bebidas_por_tipo.items()))
    
    context = {
        'bar': bar,
        'tipo_objeto': 'evento',
        'fecha_actual': timezone.now().date(),
        'bebidas_por_tipo': bebidas_por_tipo,
        'precio_cover': bar.valor_cover,
        'es_evento': True,
        'evento': evento
    }
    return render(request, 'reservador/crear_reserva.html', context)



@login_required
def crear_reserva_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    bar = evento.bar  # Obtenemos el bar dueño del evento
    
    if request.method == 'POST':
        try:
            print("\n=== INICIO DE CREACIÓN DE RESERVA DE EVENTO ===")
            print("Datos POST recibidos:", request.POST)
            
            # Verificar si es una solicitud AJAX
            is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
            
            # Obtener datos del formulario
            cantidad_personas = int(request.POST.get('cantidad_personas', 1))
            sugerencias = request.POST.get('sugerencias', '')
            fecha_hora_completa = request.POST.get('fecha_hora_completa')
            
            # Validar campos requeridos
            if not fecha_hora_completa:
                error_msg = "Debe seleccionar una fecha y hora para la reserva."
                print(f"Error: {error_msg}")
                messages.error(request, error_msg)
                if is_ajax:
                    return JsonResponse({'success': False, 'error': error_msg}, status=400)
                return redirect('reservations:crear_reserva_evento', evento_id=evento_id)
                
            try:
                from datetime import datetime as dt
                print(f"Fecha y hora recibida: {fecha_hora_completa}")
                
                # Parsear la fecha y hora ISO 8601
                fecha_hora_reserva = dt.fromisoformat(fecha_hora_completa.replace('Z', '+00:00'))
                
                # Aplicar la zona horaria de Colombia
                colombia_tz = pytz.timezone('America/Bogota')
                
                # Si la fecha/hora no tiene zona horaria, asumir que es local
                if fecha_hora_reserva.tzinfo is None:
                    fecha_hora_reserva = colombia_tz.localize(fecha_hora_reserva)
                
                print(f"Fecha/hora después de parsear: {fecha_hora_reserva}")
                
                # Validar que la fecha no sea en el pasado
                ahora = timezone.now().astimezone(colombia_tz)
                print(f"Hora actual en Colombia: {ahora}")
                
                if fecha_hora_reserva < ahora:
                    error_msg = "No se puede hacer una reserva en una fecha/hora pasada."
                    print(f"Error de validación: {error_msg}")
                    messages.error(request, error_msg)
                    if is_ajax:
                        return JsonResponse({'success': False, 'error': error_msg}, status=400)
                    return redirect('reservations:crear_reserva_evento', evento_id=evento_id)
                    
            except (ValueError, TypeError) as e:
                error_msg = f"Formato de fecha u hora inválido: {str(e)}"
                print(f"Error al procesar fecha/hora: {error_msg}")
                messages.error(request, error_msg)
                if is_ajax:
                    return JsonResponse({'success': False, 'error': error_msg}, status=400)
                return redirect('reservations:crear_reserva_evento', evento_id=evento_id)
            
            # Validar datos requeridos
            if not cantidad_personas:
                error_msg = 'Debes completar todos los campos requeridos.'
                messages.error(request, error_msg)
                if is_ajax:
                    return JsonResponse({'success': False, 'error': error_msg}, status=400)
                return redirect('reservations:crear_reserva_evento', evento_id=evento_id)
            
            # Obtener el tipo de reserva para eventos
            tipo_reserva = get_object_or_404(TipoReserva, nombre='EVENTO RESERVA')
            
            # Crear la reserva con la fecha y hora ya validadas
            print(f"Creando reserva para fecha/hora: {fecha_hora_reserva}")
            print(f"Tipo de fecha_hora_reserva: {type(fecha_hora_reserva)}")
            print(f"Valor de fecha_hora_reserva: {fecha_hora_reserva}")
            
            # Asegurarse de que la fecha/hora esté en la zona horaria correcta
            if fecha_hora_reserva.tzinfo is None:
                colombia_tz = pytz.timezone('America/Bogota')
                fecha_hora_reserva = colombia_tz.localize(fecha_hora_reserva)
            
            # Solo creamos la reserva una vez, después de procesar las bebidas
            
            # Procesar bebidas seleccionadas
            bebidas_ids = []
            bebidas_reserva = []
            total_bebidas = 0
            
            # Obtener IDs de bebidas del formulario
            if 'bebidas_ids[]' in request.POST:
                bebidas_ids = request.POST.getlist('bebidas_ids[]')
                print(f"Bebidas IDs desde array: {bebidas_ids}")
            else:
                bebidas_json = request.POST.get('bebidas_ids', '[]')
                print(f"Bebidas JSON: {bebidas_json}")
                
                if bebidas_json.strip() == '':
                    bebidas_data = []
                elif bebidas_json.startswith('[') and bebidas_json.endswith(']'):
                    # Es un array JSON
                    bebidas_data = json.loads(bebidas_json)
                    if not isinstance(bebidas_data, list):
                        bebidas_data = [bebidas_data]
                else:
                    # Es un solo ID o lista separada por comas
                    bebidas_data = [id_str.strip() for id_str in bebidas_json.split(',') if id_str.strip()]
                
                bebidas_ids = [str(item) for item in bebidas_data if str(item).strip() and str(item) != '[]']
            
            # Si aún no tenemos IDs, buscamos en los parámetros individuales de cantidad
            if not bebidas_ids:
                bebidas_ids = [
                    k.split('_')[-1] for k in request.POST.keys() 
                    if k.startswith('cantidad_bebida_') and int(request.POST.get(k, 0)) > 0
                ]
            
            print(f"Bebidas IDs finales: {bebidas_ids}")
            
            # Procesar cada bebida seleccionada
            for bebida_id in bebidas_ids:
                cantidad = int(request.POST.get(f'cantidad_bebida_{bebida_id}', 0))
                if cantidad > 0:
                    try:
                        bebida = BebidaBar.objects.get(id=bebida_id, bar=bar, disponibilidad=True)
                        subtotal = float(bebida.precio) * cantidad
                        total_bebidas += subtotal
                        
                        bebida_reserva = ReservaBebida(
                            bebida=bebida,
                            cantidad=cantidad,
                            precio_unitario=bebida.precio,
                            subtotal=subtotal
                        )
                        bebidas_reserva.append(bebida_reserva)
                        
                        # No se actualiza la disponibilidad de las bebidas aquí
                            
                    except BebidaBar.DoesNotExist:
                        print(f"Bebida con ID {bebida_id} no encontrada o no disponible")
                        continue
            
            # Calcular el valor total (precio de entrada * cantidad de sillas + bebidas)
            precio_entrada = float(evento.precio_entrada) if hasattr(evento, 'precio_entrada') and evento.precio_entrada is not None else 0.0
            valor_total = (precio_entrada * cantidad_personas) + total_bebidas
            
            # Crear la reserva para el evento con manejo de zona horaria
            # Usamos la fecha y hora ya validadas del formulario
            reserva = Reserva(
                bar=bar,
                reservador=request.user.reservador,
                tipo_reserva=tipo_reserva,
                dia_reserva=fecha_hora_reserva,  # Usamos el datetime ya validado
                cantidad_sillas=cantidad_personas,
                estado='PENDIENTE_POR_PAGO',
                sugerencias=sugerencias or f"Reserva para evento: {evento.nombre}",
                evento=evento,
                monto_reserva=Decimal(str(valor_total))  # Establecer el monto de la reserva
            )
            reserva.save()
            print(f"Reserva de evento creada con ID: {reserva.id}, Monto: {valor_total}")
            
            # Asociar las bebidas a la reserva
            if bebidas_reserva:
                for bebida_reserva in bebidas_reserva:
                    bebida_reserva.reserva = reserva
                    bebida_reserva.save()
                print(f"Se asociaron {len(bebidas_reserva)} bebidas a la reserva")
            
            print(f"Reserva de evento creada con ID: {reserva.id}")
            
            # Crear un pago pendiente
            from payments.models import Pago, MetodoPago
            
            # Obtener o crear el método de pago por defecto
            try:
                # Usamos filter().first() en lugar de get() para manejar múltiples coincidencias
                metodo_pago = MetodoPago.objects.filter(nombre='EFECTIVO', activo=True).first()
                
                # Si no hay métodos activos, creamos uno por defecto
                if not metodo_pago:
                    metodo_pago = MetodoPago.objects.create(
                        nombre='EFECTIVO',
                        activo=True,
                        es_online=False
                    )
            except Exception as e:
                # En caso de cualquier error, crear un método por defecto
                metodo_pago = MetodoPago.objects.create(
                    nombre='EFECTIVO',
                    activo=True,
                    es_online=False
                )
            
            # Crear el pago
            pago = Pago(
                reserva=reserva,
                monto=valor_total,  # Usamos la variable valor_total que ya calculamos
                metodo_pago=metodo_pago,
                status='pending',  # Usamos 'pending' que es uno de los valores válidos en ESTADOS_MP
                fecha_creacion=timezone.now()
            )
            pago.save()
            print(f"Pago creado con ID: {pago.id}, Monto: {valor_total}")
            
            # Mensaje de éxito
            success_msg = f'Reserva para el evento {evento.nombre} creada exitosamente'
            messages.success(request, success_msg)
            
            # Redirigir a la página de detalles de la reserva
            if is_ajax:
                return JsonResponse({
                    'success': True,
                    'message': success_msg,
                    'redirect': reverse('reservations:reserva_detail', kwargs={'pk': reserva.id})
                })
            return redirect('reservations:reserva_detail', pk=reserva.id)
            
        except Exception as e:
            import traceback
            print(f"Error al crear la reserva de evento: {str(e)}")
            print(traceback.format_exc())
            error_msg = 'Ocurrió un error al procesar la reserva. Por favor, inténtalo de nuevo.'
            print(f"Error en la vista: {str(e)}")
            print(traceback.format_exc())
            if is_ajax:
                return JsonResponse({'success': False, 'error': error_msg}, status=400)
            messages.error(request, error_msg)
            return redirect('reservations:crear_reserva_evento', evento_id=evento_id)
    
    # No necesitamos pasar tipos_reserva al template
    
    # Obtener todas las bebidas del bar agrupadas por tipo
    bebidas_por_tipo = {}
    bebidas = BebidaBar.objects.filter(bar=bar, disponibilidad=True).select_related('marca', 'marca__tipo_bebida')
    
    for bebida in bebidas:
        tipo_nombre = bebida.marca.tipo_bebida.nombre
        if tipo_nombre not in bebidas_por_tipo:
            bebidas_por_tipo[tipo_nombre] = {
                'tipo': bebida.marca.tipo_bebida,
                'cantidad': 0,
                'bebidas': []
            }
        bebidas_por_tipo[tipo_nombre]['bebidas'].append(bebida)
        bebidas_por_tipo[tipo_nombre]['cantidad'] += 1
    
    # Ordenar los tipos de bebida alfabéticamente
    bebidas_por_tipo = dict(sorted(bebidas_por_tipo.items()))
    
    context = {
        'bar': bar,
        'tipo_objeto': 'evento',
        'fecha_actual': timezone.now().date(),
        'bebidas_por_tipo': bebidas_por_tipo,
        'precio_cover': bar.valor_cover,
        'es_evento': True,
        'evento': evento
    }
    return render(request, 'reservador/crear_reserva.html', context)


# Vistas para TipoReserva
class TipoReservaListView(ListView):
    model = TipoReserva
    template_name = 'reservations/tipo_reserva_list.html'
    context_object_name = 'tipo_reserva_list'

class TipoReservaCreateView(CreateView):
    model = TipoReserva
    template_name = 'reservations/tipo_reserva_form.html'
    fields = ['nombre', 'descripcion']
    success_url = reverse_lazy('reservations:tipo_reserva_list')

class TipoReservaDetailView(DetailView):
    model = TipoReserva
    template_name = 'reservations/tipo_reserva_detail.html'
    context_object_name = 'tipo_reserva'

class TipoReservaUpdateView(UpdateView):
    model = TipoReserva
    template_name = 'reservations/tipo_reserva_form.html'
    fields = ['nombre', 'descripcion']
    success_url = reverse_lazy('reservations:tipo_reserva_list')

class TipoReservaDeleteView(DeleteView):
    model = TipoReserva
    template_name = 'reservations/tipo_reserva_confirm_delete.html'
    success_url = reverse_lazy('reservations:tipo_reserva_list')




class ReservaListView(LoginRequiredMixin, ListView):
    model = Reserva
    template_name = 'reservador/mis_reservas.html'
    context_object_name = 'reservas'
    paginate_by = 9  # Mostrar 9 reservas por página
    
    def get_queryset(self):
        # Obtener solo las reservas del usuario actual con las relaciones necesarias
        queryset = Reserva.objects.filter(
            reservador=self.request.user.reservador
        ).select_related(
            'bar',
            'tipo_reserva',
            'evento'  # Incluir el evento relacionado
        ).prefetch_related(
            'bar__ubicacion',  # Acceder a la ubicación del bar
            'bar__ubicacion__localidad'  # Acceder a la localidad de la ubicación
        )
        
        # Aplicar filtros
        tipo_reserva = self.request.GET.get('tipo_reserva')
        estado = self.request.GET.get('estado')
        busqueda = self.request.GET.get('busqueda', '').strip()
        orden = self.request.GET.get('orden', '-')  # Por defecto orden descendente
        
        if tipo_reserva:
            # Filtrar por tipo de reserva (1: Bar, 2: Evento)
            if tipo_reserva == '1':
                queryset = queryset.filter(evento__isnull=True)
            elif tipo_reserva == '2':
                queryset = queryset.filter(evento__isnull=False)
                
        if estado:
            queryset = queryset.filter(estado=estado)
            
        # Aplicar búsqueda de texto
        if busqueda:
            # Buscar por ID de reserva
            if busqueda.isdigit():
                queryset = queryset.filter(id=int(busqueda))
            else:
                # Buscar por nombre de bar o evento
                queryset = queryset.filter(
                    Q(bar__nombre_bar__icontains=busqueda) |
                    Q(evento__nombre__icontains=busqueda)
                )
        
        # Aplicar ordenación
        orden_campo = 'fecha_creacion'
        if orden == '-':
            orden_campo = f'-{orden_campo}'
            
        return queryset.order_by(orden_campo)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        now = timezone.now()
        now_local = timezone.localtime(now)
        today = now_local.date()
        
        # Obtener el queryset completo sin paginación para las secciones
        queryset = self.get_queryset()
        
        # Definir el rango de fechas para la consulta (lunes a domingo de la semana actual)
        start_of_week = today - timedelta(days=today.weekday())  # Lunes de esta semana
        end_of_week = start_of_week + timedelta(days=6)  # Domingo de esta semana
        
        # Convertir a datetime a medianoche para incluir todo el día
        start_date = timezone.make_aware(datetime.combine(start_of_week, datetime_time.min))
        end_date = timezone.make_aware(datetime.combine(end_of_week, datetime_time(23, 59, 59, 999999)))
        
        # Obtener reservas de la semana actual
        semana_actual_qs = queryset.filter(
            dia_reserva__range=[start_date, end_date]
        ).order_by('dia_reserva')
        
        # Aplicar paginación a las reservas de la semana (3 por página)
        page = self.request.GET.get('page_semana', 1)
        paginator = Paginator(semana_actual_qs, 3)  # 3 reservas por página
        
        try:
            semana_actual_pagina = paginator.page(page)
        except PageNotAnInteger:
            semana_actual_pagina = paginator.page(1)
        except EmptyPage:
            semana_actual_pagina = paginator.page(paginator.num_pages)
        
        # Debug: Mostrar información de las fechas
        print(f"Rango de búsqueda: {start_date} a {end_date}")
        print(f"Total de reservas en la semana: {semana_actual_qs.count()}")
        
        # Función para establecer el tipo de objeto
        def set_tipo_objeto(reserva):
            reserva.tipo_objeto = 'evento' if hasattr(reserva, 'evento') and reserva.evento else 'bar'
            # Debug: Mostrar información de cada reserva
            print(f"Reserva ID: {reserva.id}, Tipo: {reserva.tipo_objeto}, Fecha: {reserva.dia_reserva}")
            return reserva
        
        # Agregar fechas al contexto
        context['fecha_inicio_semana'] = start_date
        context['fecha_fin_semana'] = end_date
        
        # Procesar todas las colecciones de reservas
        context['reservas'] = [set_tipo_objeto(r) for r in context['reservas']]
        
        # Asignar las reservas de la semana con paginación
        semana_actual_lista = [set_tipo_objeto(r) for r in semana_actual_pagina]
        context['semana_actual'] = semana_actual_lista
        context['semana_actual_pagina'] = semana_actual_pagina
        
        # Próximas: reservas que empiezan después de esta semana
        proximas_qs = queryset.filter(
            dia_reserva__gt=end_date
        ).order_by('dia_reserva')
        context['proximas'] = [set_tipo_objeto(r) for r in proximas_qs[:10]]  # Mostrar hasta 10 próximas
        
        # Recientes: reservas pasadas (últimos 30 días)
        recientes_qs = queryset.filter(
            dia_reserva__lt=start_date,
            dia_reserva__gte=now.date() - timezone.timedelta(days=30)
        ).order_by('-dia_reserva')
        context['recientes'] = [set_tipo_objeto(r) for r in recientes_qs[:10]]  # Mostrar hasta 10 recientes
        
        # Añadir filtros y opciones al contexto
        context['filtro_tipo'] = self.request.GET.get('tipo', '')
        context['filtro_estado'] = self.request.GET.get('estado', '')
        context['tipos_reserva'] = TipoReserva.objects.all()
        context['estados_reserva'] = Reserva.ESTADOS
        
        return context
class ReservaCreateView(CreateView):
    model = Reserva
    template_name = 'reservations/reserva_form.html'
    fields = ['tipo_reserva', 'fecha', 'hora_inicio', 'hora_fin', 'cantidad_personas', 'bar', 'estado', 'valor_total']
    success_url = reverse_lazy('reservations:reserva_list')

    def get_initial(self):
        initial = super().get_initial()
        # Obtener el ID del evento de la URL
        evento_id = self.request.GET.get('evento_id')
        if evento_id:
            try:
                evento = Evento.objects.get(id=evento_id)
                # Pre-llenar los campos con la información del evento
                initial.update({
                    'bar': evento.bar,
                    'fecha': evento.fecha_inicio.date(),
                    'hora_inicio': evento.fecha_inicio.time(),
                    'hora_fin': evento.fecha_fin.time(),
                    'valor_total': evento.precio_entrada if hasattr(evento, 'precio_entrada') else 0,
                })
            except Evento.DoesNotExist:
                pass
        return initial

    def form_valid(self, form):
        # Asignar automáticamente el usuario actual como el reservador
        if self.request.user.is_authenticated and hasattr(self.request.user, 'reservador'):
            form.instance.reservador = self.request.user.reservador
        return super().form_valid(form)

class ReservaDetailView(DetailView):
    model = Reserva
    template_name = 'reservador/detalle_reserva.html'
    context_object_name = 'reserva'

class ReservaUpdateView(UpdateView):
    model = Reserva
    template_name = 'reservations/reserva_form.html'
    fields = ['tipo_reserva', 'fecha', 'hora_inicio', 'hora_fin', 'cantidad_personas', 'bar', 'reservador', 'estado', 'valor_total']
    success_url = reverse_lazy('reservations:reserva_list')

import logging
logger = logging.getLogger(__name__)

from django.db import transaction

@login_required
@require_http_methods(["POST"])
@transaction.atomic
def eliminar_reserva(request, pk):
    logger.info(f"=== SOLICITUD DE ELIMINACIÓN DE RESERVA ===")
    logger.info(f"Usuario: {request.user}")
    logger.info(f"Reserva ID: {pk}")
    logger.info(f"Método: {request.method}")
    logger.info(f"Datos POST: {request.POST}")
    
    try:
        # Obtener la reserva
        logger.info("Buscando la reserva en la base de datos...")
        reserva = Reserva.objects.select_for_update().get(pk=pk)
        logger.info(f"Reserva encontrada - ID: {reserva.id}, Estado: {reserva.estado}")
        
        # Verificar permisos
        logger.info("Verificando permisos...")
        if request.user != reserva.reservador.usuario and not request.user.is_staff:
            error_msg = f'Usuario {request.user} no tiene permiso para eliminar la reserva {reserva.id}'
            logger.warning(error_msg)
            messages.error(request, 'No tienes permiso para eliminar esta reserva.')
            return redirect('reservations:reserva_detail', pk=pk)
        
        # Verificar estado
        logger.info(f"Verificando estado de la reserva: {reserva.estado}")
        if reserva.estado not in ['PENDIENTE_POR_PAGO', 'POR PAGAR']:
            error_msg = f'No se puede eliminar una reserva con estado: {reserva.estado}'
            logger.warning(error_msg)
            messages.error(request, f'No se puede eliminar una reserva con estado: {reserva.get_estado_display()}')
            return redirect('reservations:reserva_detail', pk=pk)
        
        # Eliminar relaciones con bebidas
        logger.info("Eliminando bebidas relacionadas...")
        bebidas_eliminadas = reserva.bebidas_reserva.all().delete()
        logger.info(f"Bebidas eliminadas: {bebidas_eliminadas}")
        
        # Eliminar pago relacionado (es una relación OneToOne)
        logger.info("Eliminando pago relacionado...")
        if hasattr(reserva, 'pago'):
            reserva.pago.delete()
            logger.info("Pago eliminado exitosamente")
        else:
            logger.info("No se encontró pago relacionado")
        
        # Eliminar la reserva
        reserva_id = reserva.id
        logger.info(f"Eliminando reserva ID: {reserva_id}...")
        reserva.delete()
        
        success_msg = f'La reserva #{reserva_id} ha sido eliminada exitosamente.'
        logger.info(success_msg)
        messages.success(request, success_msg)
        return redirect('reservations:reserva_list')
        
    except Reserva.DoesNotExist:
        error_msg = f'La reserva con ID {pk} no existe o ya ha sido eliminada'
        logger.error(error_msg)
        messages.error(request, 'La reserva no existe o ya ha sido eliminada')
        return redirect('reservations:reserva_list')
        
    except Exception as e:
        error_msg = f'Error al eliminar la reserva: {str(e)}'
        logger.error(error_msg, exc_info=True)
        messages.error(request, f'Error al eliminar la reserva: {str(e)}')
        return redirect('reservations:reserva_detail', pk=pk)


class CancelarReservaView(LoginRequiredMixin, View):
    """
    View para cancelar una reserva cambiando su estado a CANCELADA
    """
    def get(self, request, *args, **kwargs):
        # Si se accede por GET, redirigir a la lista de reservas con mensaje de error
        messages.error(request, 'Método no permitido. Por favor, use el formulario de cancelación.')
        return redirect('reservations:reserva_list')
        
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        try:
            print("\n=== INICIO DE CANCELACIÓN DE RESERVA ===")
            print(f"Usuario: {request.user}")
            print(f"Método: {request.method}")
            print(f"Datos POST: {request.POST}")
            print(f"Datos GET: {request.GET}")
            print(f"Headers: {dict(request.headers)}")
            
            # Obtener la reserva con select_for_update para bloquear el registro
            reserva = get_object_or_404(Reserva.objects.select_for_update(), id=self.kwargs['pk'])
            print(f"Reserva ID: {reserva.id}, Estado actual: {reserva.estado}")
            
            # Verificar que el usuario sea el dueño de la reserva o staff
            if request.user != reserva.reservador.usuario and not request.user.is_staff:
                error_msg = f'Usuario {request.user} no tiene permiso para cancelar la reserva {reserva.id}'
                print(error_msg)
                messages.error(request, 'No tienes permiso para cancelar esta reserva.')
                return redirect('reservations:reserva_list')
            
            # Verificar que la reserva puede ser cancelada (solo estado ACTIVA)
            if reserva.estado != 'ACTIVA':
                error_msg = f'Solo se pueden cancelar reservas en estado ACTIVA. Estado actual: {reserva.get_estado_display()}'
                print(error_msg)
                messages.error(request, error_msg)
                return redirect('reservations:reserva_list')
            
            # Usar el método cancelar() del modelo que maneja la lógica de cancelación
            try:
                reserva.cancelar()
                
                # Obtener el nombre del usuario de manera segura
                try:
                    nombre_usuario = getattr(reserva.reservador.usuario, 'get_full_name', 
                                          lambda: getattr(reserva.reservador.usuario, 'username', 'Usuario'))()
                except Exception as e:
                    print(f"Error al obtener nombre de usuario: {str(e)}")
                    nombre_usuario = 'Usuario'
                
                info_reserva = {
                    'bar': getattr(reserva.bar, 'nombre_bar', 'Bar no disponible'),
                    'fecha': reserva.dia_reserva.strftime('%d/%m/%Y %I:%M %p') if reserva.dia_reserva else 'Fecha no disponible',
                    'usuario': nombre_usuario,
                    'email': getattr(reserva.reservador.usuario, 'email', '')
                }
                
                # Registrar en el log
                logger.info(f'Reserva {reserva.id} cancelada exitosamente')
                
                # Enviar correo de confirmación
                try:
                    if getattr(settings, 'ENABLE_EMAILS', False):
                        subject = f'Cancelación de tu reserva en {info_reserva["bar"]}'
                        message = f'''Hola {info_reserva["usuario"]},
                        
    Tu reserva en {info_reserva["bar"]} para el {info_reserva["fecha"]} ha sido cancelada.
    
    Se ha acreditado el monto de ${reserva.monto_reserva:.2f} a tu saldo para futuras reservas.
    
    Si no realizaste esta acción, por favor contacta con el soporte.
    
    Saludos,
    El equipo de FarraZone'''
                        
                        send_mail(
                            subject=subject,
                            message=message,
                            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@farrazone.com'),
                            recipient_list=[info_reserva['email']],
                            fail_silently=True,
                        )
                        print("Correo de confirmación enviado")
                    
                    success_msg = f'Reserva #{reserva.id} cancelada exitosamente. Se ha acreditado ${reserva.monto_reserva:.2f} a tu saldo.'
                    messages.success(request, success_msg)
                    
                except Exception as email_error:
                    logger.error(f'Error al enviar correo de cancelación: {str(email_error)}')
                    # No fallar la operación solo por no poder enviar el correo
                    messages.success(request, f'La reserva ha sido cancelada y se ha acreditado ${reserva.monto_reserva:.2f} a tu saldo, pero hubo un error al enviar el correo de confirmación.')
                
                return redirect('reservations:reserva_list')
                
            except ValueError as e:
                error_msg = f'Error al cancelar la reserva: {str(e)}'
                print(error_msg)
                logger.error(error_msg)
                messages.error(request, error_msg)
                return redirect('reservations:reserva_list')
                
            except Exception as e:
                error_msg = f'Ocurrió un error inesperado al cancelar la reserva: {str(e)}'
                logger.error(error_msg, exc_info=True)
                messages.error(request, error_msg)
                return redirect('reservations:reserva_list')
                
        except Exception as e:
            error_msg = f'Error inesperado: {str(e)}'
            logger.error(error_msg, exc_info=True)
            messages.error(request, 'Ocurrió un error al procesar la solicitud. Por favor, inténtalo de nuevo.')
            return redirect('reservations:reserva_list')

class ReservaDeleteView(DeleteView):
    model = Reserva
    template_name = 'reservations/reserva_confirm_delete.html'
    success_url = reverse_lazy('reservations:reserva_list')

class ActualizarEstadoReservaView(LoginRequiredMixin, View):
    """
    View para actualizar el estado de una reserva (Asistió/No Asistió/Cancelar)
    """
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        try:
            reserva_id = self.kwargs.get('pk')
            nuevo_estado = request.POST.get('nuevo_estado')
            
            if not nuevo_estado or nuevo_estado not in ['ASISTIO', 'NO_ASISTIO', 'CANCELADA']:
                messages.error(request, 'Estado de reserva no válido')
                return redirect('reservations:gestor_reserva_detail', pk=reserva_id)
            
            # Obtener la reserva con bloqueo para evitar condiciones de carrera
            reserva = get_object_or_404(
                Reserva.objects.select_for_update(), 
                id=reserva_id,
                bar__usuario=request.user  # Solo el dueño del bar puede actualizar el estado
            )
            
            # Verificar que la reserva está en un estado que permite el cambio
            if reserva.estado not in ['ACTIVA', 'POR PAGAR', 'PENDIENTE_POR_PAGO']:
                messages.error(request, f'No se puede actualizar el estado de una reserva {reserva.get_estado_display()}')
                return redirect('reservations:gestor_reserva_detail', pk=reserva_id)
            
            # Validar si ha pasado el tiempo para marcar como No Asistió
            if nuevo_estado == 'NO_ASISTIO':
                # Usar dia_reserva que ya es un DateTimeField
                tiempo_transcurrido = timezone.now() - reserva.dia_reserva
                if tiempo_transcurrido < timedelta(hours=12):
                    messages.error(
                        request,
                        'No se puede marcar como No Asistió hasta que hayan pasado 12 horas de la hora de la reserva.'
                    )
                    return redirect('reservations:gestor_reserva_detail', pk=reserva_id)
            
            # Guardar el estado anterior para mensajes
            estado_anterior = reserva.estado
            
            # Actualizar el estado de la reserva
            reserva.estado = nuevo_estado
            
            # Guardar sin validar la fecha para estados de asistencia
            if nuevo_estado in ['ASISTIO', 'NO_ASISTIO']:
                # Usar update para evitar la validación de clean()
                Reserva.objects.filter(pk=reserva.pk).update(
                    estado=nuevo_estado,
                    fecha_actualizacion=timezone.now()
                )
            else:
                reserva.save()
            
            # Manejar cada caso de estado
            if nuevo_estado == 'ASISTIO':
                # Calcular el monto a transferir (97% del monto de la reserva)
                monto_transferir = reserva.monto_reserva * Decimal('0.97')
                
                # Actualizar el saldo del gestor de bar
                gestor_bar = reserva.bar
                gestor_bar.saldo += monto_transferir
                gestor_bar.save()
                
                messages.success(
                    request, 
                    f'Reserva marcada como Asistida. Se ha acreditado ${monto_transferir:.2f} al saldo del bar.'
                )
                
            elif nuevo_estado == 'NO_ASISTIO':
                # Calcular la multa (1% o 20 pesos, lo que sea mayor)
                multa = max(reserva.monto_reserva * Decimal('0.01'), Decimal('20.00'))
                monto_reembolso = max(Decimal('0.00'), reserva.monto_reserva - multa)
                
                # Reembolsar al reservador (monto total - multa)
                reservador = reserva.reservador
                reservador.saldo += monto_reembolso
                reservador.save()
                
                # Monto fijo para el bar (10 pesos)
                monto_para_bar = Decimal('10.00')
                gestor_bar = reserva.bar
                gestor_bar.saldo += monto_para_bar
                gestor_bar.save()
                
                messages.warning(
                    request,
                    f'Reserva marcada como No Asistió. Se ha aplicado una multa de ${multa:.2f} y se ha reembolsado ${monto_reembolso:.2f} al reservador.'
                )
            #     # Calcular la multa (10% o 20,000, lo que sea mayor)
            #     multa = max(reserva.monto_reserva * Decimal('0.10'), Decimal('20000.00'))
            #     monto_reembolso = max(Decimal('0.00'), reserva.monto_reserva - multa)
                
            #     # Reembolsar al reservador (monto total - multa)
            #     reservador = reserva.reservador
            #     reservador.saldo += monto_reembolso
            #     reservador.save()
                
            #     # Registrar la multa fija de $10,000 para el bar
            #     monto_para_bar = Decimal('10000.00')
            #     gestor_bar = reserva.bar
            #     gestor_bar.saldo += monto_para_bar
            #     gestor_bar.save()
                
            #     messages.warning(
            #         request,
            #         f'Reserva marcada como No Asistió. Se ha aplicado una multa de ${multa:.2f} y se ha reembolsado ${monto_reembolso:.2f} al reservador.'
            #     )
                
            elif nuevo_estado == 'CANCELADA':
                # Reembolsar el 100% al reservador
                reservador = reserva.reservador
                reservador.saldo += reserva.monto_reserva
                reservador.save()
                
                messages.success(
                    request,
                    f'Reserva cancelada. Se ha reembolsado el 100% (${reserva.monto_reserva:.2f}) al saldo del reservador.'
                )
            
            return redirect('reservations:gestor_reserva_detail', pk=reserva_id)
            
        except Exception as e:
            logger.error(f'Error al actualizar estado de reserva: {str(e)}', exc_info=True)
            messages.error(
                request, 
                'Ocurrió un error al actualizar el estado de la reserva. Por favor, inténtalo de nuevo.'
            )
            return redirect('reservations:gestor_reserva_detail', pk=reserva_id)


class GestorReservaDetailView(LoginRequiredMixin, DetailView):
    model = Reserva
    template_name = 'gestorBar/detalle_reserva_gestorBar.html'
    context_object_name = 'reserva'
    
    def get_queryset(self):
        # Only allow the bar manager to see their own bar's reservations
        bar = get_object_or_404(GestorBar, usuario=self.request.user)
        return Reserva.objects.filter(bar=bar).select_related('reservador', 'bar', 'tipo_reserva', 'evento')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        reserva = self.get_object()
        
        # Get all bebidas for this reserva
        reservas_bebidas = ReservaBebida.objects.filter(reserva=reserva).select_related('bebida')
        
        # Calculate the total from reservas_bebidas
        total = sum(rb.subtotal for rb in reservas_bebidas) if reservas_bebidas else 0
        
        # Add to context
        context['now'] = timezone.now()
        context['reservas_bebidas'] = reservas_bebidas
        context['total_bebidas'] = total
        
        return context


class GestionReservasView(LoginRequiredMixin, ListView):
    model = Reserva
    template_name = 'gestorBar/gestion_reserva.html'
    context_object_name = 'reserva_list'
    paginate_by = 10
    
    def get_queryset(self):
        # Obtener el bar del usuario actual
        bar = get_object_or_404(GestorBar, usuario=self.request.user)
        
        # Filtrar reservas del bar actual
        queryset = Reserva.objects.filter(bar=bar).select_related('reservador', 'bar', 'tipo_reserva')
        
        # Aplicar filtros
        search = self.request.GET.get('search')
        estado = self.request.GET.get('estado')
        fecha_desde = self.request.GET.get('fecha_desde')
        fecha_hasta = self.request.GET.get('fecha_hasta')
        personas = self.request.GET.get('personas')
        
        if search:
            queryset = queryset.filter(
                Q(reservador__first_name__icontains=search) |
                Q(reservador__last_name__icontains=search) |
                Q(reservador__email__icontains=search) |
                Q(id__icontains=search)
            )
            
        if estado:
            queryset = queryset.filter(estado=estado)
            
        if fecha_desde:
            queryset = queryset.filter(dia_reserva__gte=fecha_desde)
            
        if fecha_hasta:
            queryset = queryset.filter(dia_reserva__lte=fecha_hasta)
            
        if personas:
            if personas == '1-5':
                queryset = queryset.filter(cantidad_sillas__range=(1, 5))
            elif personas == '6-10':
                queryset = queryset.filter(cantidad_sillas__range=(6, 10))
            elif personas == '11-20':
                queryset = queryset.filter(cantidad_sillas__range=(11, 20))
            elif personas == '20+':
                queryset = queryset.filter(cantidad_sillas__gt=20)
        
        # Ordenar por fecha de creación más reciente primero
        return queryset.order_by('-fecha_creacion')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Obtener el bar del usuario actual
        context['bar'] = get_object_or_404(GestorBar, usuario=self.request.user)
        # Pasar los filtros actuales al contexto
        context['filtros'] = {
            'search': self.request.GET.get('search', ''),
            'estado': self.request.GET.get('estado', ''),
            'fecha_desde': self.request.GET.get('fecha_desde', ''),
            'fecha_hasta': self.request.GET.get('fecha_hasta', ''),
            'personas': self.request.GET.get('personas', ''),
        }
        return context

def get_minimo_botellas(cantidad_personas):
    """Retorna la cantidad mínima de botellas requeridas según el número de personas."""
    cantidad = int(cantidad_personas)
    if cantidad <= 5:
        return 1
    elif cantidad <= 12:
        return 2
    elif cantidad <= 25:
        return 3
    elif cantidad <= 50:
        return 4
    else:
        return 5

from django.http import JsonResponse
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta

# Vista que devuelve datos de reservas para el dashboard del gestor de bar.
@login_required
def dashboard_reservas_data(request):
    """
    Vista que devuelve datos de reservas para el dashboard del gestor de bar.
    """
    # Obtener el bar del gestor logueado
    if not hasattr(request.user, 'gestorbar'):
        return JsonResponse({'error': 'Usuario no tiene un bar asociado'}, status=400)
    
    bar = request.user.gestorbar
    
    # Inicializar variables de fecha
    start_date = None
    end_date = None
    
    # Verificar si se seleccionó el rango 'Todas' primero
    is_all_time = request.GET.get('range', '').lower() == 'todas' or \
                 (not request.GET.get('start_date') and not request.GET.get('end_date'))
    
    # Si es 'Todas', no aplicar filtro de fechas
    if is_all_time:
        print("Modo 'Todas' activado - No se aplicará filtro de fechas")
        apply_date_filter = False
    else:
        # Rango por defecto (últimos 7 días)
        end_date = timezone.now().date()
        start_date = end_date - timedelta(days=6)
        apply_date_filter = True
        
        # Filtrar por fechas si vienen en la petición
        if 'start_date' in request.GET and 'end_date' in request.GET and request.GET['start_date'] and request.GET['end_date']:
            try:
                start_date = timezone.datetime.strptime(request.GET['start_date'], '%Y-%m-%d').date()
                end_date = timezone.datetime.strptime(request.GET['end_date'], '%Y-%m-%d').date()
            except ValueError:
                return JsonResponse({'error': 'Formato de fecha inválido. Use YYYY-MM-DD'}, status=400)
    
    # Filtrar por tipo de reserva si viene en la petición
    tipo_reserva = request.GET.get('tipo', 'all')
    
    # Consulta base
    print(f"\n=== Parámetros de la petición ===")
    print(f"Start date: {start_date}, End date: {end_date}")
    print(f"Tipo de reserva: {tipo_reserva}")
    
    # Obtener todas las reservas del bar
    reservas = Reserva.objects.filter(bar=bar)
    total_reservas = reservas.count()
    print(f"Total de reservas sin filtrar: {total_reservas}")
    
    # Aplicar filtro de fechas solo si no es 'Todas'
    if apply_date_filter:
        print(f"Aplicando filtro de fechas: {start_date} a {end_date}")
        reservas = reservas.filter(dia_reserva__date__range=[start_date, end_date])
        print(f"Total de reservas después de filtrar por fecha: {reservas.count()}")
    else:
        print("Modo 'Todas' activado - Mostrando todas las reservas")
    
    print(f"Total de reservas después de filtrar: {reservas.count()}")
    
    # Filtrar por tipo de reserva si se especificó
    if tipo_reserva and tipo_reserva != 'all':
        reservas = reservas.filter(tipo_reserva__nombre=tipo_reserva)
    
    # Obtener conteo por estado
    status_counts = {}
    for item in reservas.values('estado').annotate(total=Count('id')):
        status_counts[item['estado']] = item['total']
    
    # Inicializar todos los estados posibles con 0
    estados_posibles = ['ACTIVA', 'PENDIENTE_POR_PAGO', 'POR PAGAR', 'CANCELADA', 'RECHAZADA', 'FINALIZADA', 'ASISTIO', 'NO_ASISTIO']
    for estado in estados_posibles:
        if estado not in status_counts:
            status_counts[estado] = 0
    
    print("\n=== Conteo por estado ===")
    for estado, total in status_counts.items():
        print(f"{estado}: {total}")
    
    # Preparar datos para la gráfica (agrupar por fecha)
    daily_data = reservas.values('dia_reserva__date').annotate(
        total=Count('id')
    ).order_by('dia_reserva__date')
    
    # Calcular totales
    total_reservas = reservas.count()
    
    # Calcular promedio por reserva
    promedio_reserva = 0  # Inicializamos en 0 por defecto
    
    # Calcular asistencias
    # Solo contamos los estados 'ASISTIO' y 'NO_ASISTIO' para las estadísticas de asistencia
    asistieron = status_counts.get('ASISTIO', 0)
    no_asistieron = status_counts.get('NO_ASISTIO', 0)
    total_asistencia = asistieron + no_asistieron
    
    asistencias = {
        'asistieron': asistieron,
        'no_asistieron': no_asistieron,
        'total': total_asistencia if total_asistencia > 0 else 1  # Evitar división por cero
    }
    
    # Preparar response
    from decimal import Decimal
    
    # Convertir Decimal a float para serialización JSON
    def decimal_default(obj):
        if isinstance(obj, Decimal):
            return float(obj)
        raise TypeError(f"Object of type {type(obj)} is not JSON serializable")
    
    data = {
        'total_reservas': total_reservas,
        'promedio_por_reserva': float(promedio_reserva) if promedio_reserva else 0.0,
        'status_counts': {
            'ACTIVA': int(status_counts.get('ACTIVA', 0)),
            'PENDIENTE_POR_PAGO': int(status_counts.get('PENDIENTE_POR_PAGO', 0)),
            'POR PAGAR': int(status_counts.get('POR PAGAR', 0)),
            'CANCELADA': int(status_counts.get('CANCELADA', 0)),
            'RECHAZADA': int(status_counts.get('RECHAZADA', 0)),
            'FINALIZADA': int(status_counts.get('FINALIZADA', 0)),
            'ASISTIO': int(status_counts.get('ASISTIO', 0)),
            'NO_ASISTIO': int(status_counts.get('NO_ASISTIO', 0))
        },
        'asistencias': {
            'asistieron': int(asistencias.get('asistieron', 0)),
            'no_asistieron': int(asistencias.get('no_asistieron', 0)),
            'total': int(asistencias.get('total', 0))
        },
        'daily_data': {
            'labels': [item['dia_reserva__date'].strftime('%Y-%m-%d') for item in daily_data],
            'values': [int(item['total']) for item in daily_data]
        }
    }
    
    return JsonResponse(data)