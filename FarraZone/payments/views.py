import mercadopago
import json
import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView, TemplateView, View
from django.db.models import Sum, Count, Q
from bars.models import GestorBar
from django.urls import reverse_lazy, reverse
from .models import MetodoPago, Pago
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponse, JsonResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST, require_http_methods
from django.utils import timezone
from reservations.models import Reserva
from decimal import Decimal

# Vista para mostrar la factura de un pago
class FacturaDetailView(LoginRequiredMixin, DetailView):
    model = Pago
    template_name = 'reservador/factura_reservador.html'
    context_object_name = 'factura'
    
    def get_queryset(self):
        # Buscar el pago relacionado con la reserva
        return Pago.objects.filter(
            reserva_id=self.kwargs['pk'],
            reserva__reservador__usuario=self.request.user
        )
    
    def get(self, request, *args, **kwargs):
        try:
            # Intentar restaurar la sesión del usuario si no está autenticado
            if not request.user.is_authenticated and 'user_id' in request.session:
                from django.contrib.auth import login
                from django.contrib.auth import get_user_model
                User = get_user_model()
                try:
                    user = User.objects.get(id=request.session['user_id'])
                    login(request, user, backend='django.contrib.auth.backends.ModelBackend')
                except (User.DoesNotExist, KeyError):
                    pass

            # Obtener la reserva para verificar permisos
            reserva = get_object_or_404(
                Reserva,
                id=self.kwargs['pk']
            )
            
            # Verificar que el usuario sea el dueño de la reserva
            if request.user.is_authenticated and reserva.reservador.usuario != request.user:
                raise Http404("No tienes permiso para ver esta factura")
            elif not request.user.is_authenticated:
                # Si después de intentar restaurar la sesión el usuario sigue sin autenticarse
                return redirect('account_login')
            
            # Intentar obtener el pago asociado
            try:
                self.object = self.get_queryset().latest('fecha_creacion')
                context = self.get_context_data(object=self.object)
                return self.render_to_response(context)
                
            except Pago.DoesNotExist:
                # Si no hay pago, redirigir al detalle de la reserva con un mensaje
                messages.warning(request, 'Aún no se ha registrado ningún pago para esta reserva.')
                return redirect('reservations:reserva_detail', pk=reserva.id)
                
        except Exception as e:
            messages.error(request, f'Error al cargar la factura: {str(e)}')
            return redirect('core:home')

# Vistas para MetodoPago
class MetodoPagoListView(ListView):
    model = MetodoPago
    template_name = 'payments/metodo_pago_list.html'
    context_object_name = 'metodo_pago_list'

class MetodoPagoCreateView(CreateView):
    model = MetodoPago
    template_name = 'payments/metodo_pago_form.html'
    fields = ['nombre', 'descripcion']
    success_url = reverse_lazy('payments:metodo_pago_list')

class MetodoPagoDetailView(DetailView):
    model = MetodoPago
    template_name = 'payments/metodo_pago_detail.html'
    context_object_name = 'metodo_pago'

class MetodoPagoUpdateView(UpdateView):
    model = MetodoPago
    template_name = 'payments/metodo_pago_form.html'
    fields = ['nombre', 'descripcion']
    success_url = reverse_lazy('payments:metodo_pago_list')

class MetodoPagoDeleteView(DeleteView):
    model = MetodoPago
    template_name = 'payments/metodo_pago_confirm_delete.html'
    success_url = reverse_lazy('payments:metodo_pago_list')

# Vistas para Pago
class PagoListView(ListView):
    model = Pago
    template_name = 'payments/pago_list.html'
    context_object_name = 'pago_list'

class PagoCreateView(CreateView):
    model = Pago
    template_name = 'payments/pago_form.html'
    fields = ['reserva', 'metodo_pago', 'monto', 'fecha_pago', 'estado']
    success_url = reverse_lazy('payments:pago_list')

class PagoDetailView(DetailView):
    model = Pago
    template_name = 'payments/pago_detail.html'
    context_object_name = 'pago'

class PagoUpdateView(UpdateView):
    model = Pago
    template_name = 'payments/pago_form.html'
    fields = ['reserva', 'metodo_pago', 'monto', 'fecha_pago', 'estado']
    success_url = reverse_lazy('payments:pago_list')

class PagoDeleteView(LoginRequiredMixin, DeleteView):
    model = Pago
    template_name = 'payments/pago_confirm_delete.html'
    success_url = reverse_lazy('payments:pago_list')


class ReportePagosView(LoginRequiredMixin, ListView):
    template_name = 'gestorBar/reporte_pagos.html'
    model = Pago
    context_object_name = 'pagos'
    paginate_by = 10  # Número de elementos por página
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Obtener parámetros de filtrado
        self.fecha_inicio = self.request.GET.get('fecha_inicio')
        self.fecha_fin = self.request.GET.get('fecha_fin')
        self.status = self.request.GET.get('status')
        
        # Aplicar filtros
        if self.fecha_inicio:
            queryset = queryset.filter(fecha_creacion__gte=self.fecha_inicio)
        if self.fecha_fin:
            # Asegurarse de incluir todo el día de la fecha fin
            from datetime import datetime, timedelta
            fecha_fin = datetime.strptime(self.fecha_fin, '%Y-%m-%d') + timedelta(days=1)
            queryset = queryset.filter(fecha_creacion__lt=fecha_fin)
        if self.status:
            queryset = queryset.filter(status=self.status)
            
        return queryset.order_by('-fecha_creacion')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Obtener el queryset sin paginación para los totales
        queryset = self.get_queryset()
        
        # Calcular totales
        total_recaudado = queryset.filter(status='approved').aggregate(Sum('monto'))['monto__sum'] or 0
        pagos_exitosos = queryset.filter(status='approved').count()
        pagos_pendientes = queryset.filter(status='pending').count()
        
        # Obtener el saldo del bar del usuario actual
        try:
            gestor_bar = GestorBar.objects.get(usuario=self.request.user)
            saldo_bar = gestor_bar.saldo
        except GestorBar.DoesNotExist:
            saldo_bar = 0
            
        # Agregar al contexto
        context.update({
            'total_recaudado': total_recaudado,
            'pagos_exitosos': pagos_exitosos,
            'pagos_pendientes': pagos_pendientes,
            'saldo_bar': saldo_bar,
            'filtros': {
                'fecha_inicio': self.fecha_inicio,
                'fecha_fin': self.fecha_fin,
                'status': self.status
            }
        })
        
        return context


def get_mp_client():
    """Retorna una instancia del cliente de Mercado Pago"""
    sdk = mercadopago.SDK(settings.MERCADO_PAGO_ACCESS_TOKEN)
    return sdk

@login_required
def procesar_pago_mp(request, reserva_id):
    """Crea una preferencia de pago en Mercado Pago"""
    reserva = get_object_or_404(Reserva, id=reserva_id, reservador__usuario=request.user)
    
    # Verificar que la reserva esté pendiente de pago
    if reserva.estado != 'PENDIENTE_POR_PAGO':
        return redirect('reservations:reserva_detail', pk=reserva.id)
    
    # Calcular el monto total manualmente para evitar problemas con los métodos
    total_cover = reserva.cantidad_sillas * (reserva.bar.valor_cover if hasattr(reserva.bar, 'valor_cover') else 0)
    
    # Asegurar que el monto cumpla con el mínimo de Mercado Pago (10,000 COP)
    monto_minimo = Decimal('1.00')
    if total_cover < monto_minimo:
        total_cover = monto_minimo
        print(f"Ajustando monto al mínimo requerido por Mercado Pago: {total_cover} COP")
    
    total_bebidas = sum(bebida.subtotal for bebida in reserva.bebidas_reserva.all())
    monto_total = total_cover + total_bebidas
    
    # Obtener o crear el método de pago de Mercado Pago
    metodo_pago, _ = MetodoPago.objects.get_or_create(
        nombre='MERCADO_PAGO',
        defaults={
            'activo': True,
            'es_online': True
        }
    )
    
    # Obtener o crear el pago
    pago, created = Pago.objects.get_or_create(
        reserva=reserva,
        defaults={
            'monto': monto_total,
            'metodo_pago': metodo_pago,
            'status': 'pending',
            'moneda': 'COP',
            'status_detail': 'Pendiente de pago en Mercado Pago'
        }
    )
    
    # Configurar el cliente de Mercado Pago
    sdk = get_mp_client()
    
    # Obtener la URL base de las configuraciones o del request
    from django.conf import settings
    base_url = getattr(settings, 'SITE_URL', request.build_absolute_uri('/')[:-1])
    
    # Construir las rutas relativas
    success_path = reverse('payments:pago_exitoso', args=[pago.id])
    pending_path = reverse('payments:pago_pendiente', args=[pago.id])
    failure_path = reverse('payments:pago_error', args=[pago.id])
    notification_path = reverse('payments:webhook_mp')
    
    # Construir URLs completas forzando HTTPS
    def ensure_https(url):
        if url.startswith('http://'):
            return url.replace('http://', 'https://', 1)
        elif not url.startswith('https://'):
            return f'https://{url}'
        return url
    
    success_url = ensure_https(f"{base_url}{success_path}")
    pending_url = ensure_https(f"{base_url}{pending_path}")
    failure_url = ensure_https(f"{base_url}{failure_path}")
    notification_url = ensure_https(f"{base_url}{notification_path}")
    
    # Log para depuración
    print("URLs generadas:")
    print(f"- Success: {success_url}")
    print(f"- Pending: {pending_url}")
    print(f"- Failure: {failure_url}")
    print(f"- Notification: {notification_url}")
    
    # Configurar los datos de la preferencia
    # Ajustar monto mínimo según el entorno (sandbox: 500, producción: 10000)
    monto_minimo = 500.00 if settings.DEBUG else 10000.00
    monto_a_pagar = float(monto_total)  # Usamos el monto ya calculado
    
    if monto_a_pagar < monto_minimo:
        monto_a_pagar = monto_minimo
        print(f"Ajustando monto al mínimo requerido por Mercado Pago ({'sandbox' if settings.DEBUG else 'producción'}): {monto_a_pagar} COP")
    
    preference_data = {
        "items": [
            {
                "title": f"Reserva #{reserva.id} - {reserva.bar.nombre_bar}",
                "quantity": 1,
                "unit_price": monto_a_pagar,
                "currency_id": "COP"
            }
        ],
        "payer": {
            "name": f"{reserva.reservador.usuario.nombre} {reserva.reservador.usuario.apellido}" if hasattr(reserva.reservador.usuario, 'nombre') and hasattr(reserva.reservador.usuario, 'apellido') else 'Cliente',
            "email": reserva.reservador.usuario.email
        },
        "back_urls": {
            "success": success_url,
            "pending": pending_url,
            "failure": failure_url
        },
        "external_reference": str(pago.id),
        "notification_url": notification_url,
    }
    
    try:
        print("Creando preferencia con datos:", json.dumps(preference_data, indent=2))  # Log de depuración
        
        # Crear la preferencia
        preference = sdk.preference().create(preference_data)
        print("Respuesta de Mercado Pago:", json.dumps(preference, indent=2))  # Log de depuración
        
        # Verificar si hay error en la respuesta
        if 'response' not in preference or 'id' not in preference['response']:
            error_msg = preference.get('message', 'Error desconocido al crear preferencia')
            if isinstance(error_msg, dict):
                error_msg = error_msg.get('message', str(error_msg))
            error_cause = preference.get('response', {}).get('cause', 'No se proporcionó causa')
            error_status = preference.get('status', 'Desconocido')
            print(f"Error detallado de Mercado Pago: {error_msg}")
            print(f"Causa: {error_cause}, Status: {error_status}")
            raise Exception(f"Error al crear preferencia: {error_msg} (Status: {error_status}, Causa: {error_cause})")
        
        # Actualizar el pago con la información de la preferencia
        pago.preference_id = preference['response']['id']
        pago.status = 'pending'
        pago.status_detail = 'Pendiente MP'
        pago.save(update_fields=['status', 'status_detail', 'preference_id'])
        
        # Verificar que la URL de redirección existe
        if 'init_point' not in preference['response']:
            print("No se encontró init_point en la respuesta:", preference)  # Log de depuración
            raise Exception("No se pudo obtener la URL de pago")
        
        # Guardar el ID de usuario en la sesión para recuperarlo después del pago
        request.session['user_id'] = str(request.user.id)
        request.session['session_key'] = request.session.session_key
        request.session.save()
        
        # Redirigir a Mercado Pago
        init_point = preference['response']['init_point']
        print(f"Redirigiendo a: {init_point}")  # Log de depuración
        return redirect(init_point)
        
    except Exception as e:
        # Registrar el error de manera más detallada
        import traceback
        error_trace = traceback.format_exc()
        print(f"Error en procesar_pago_mp: {str(e)}\n{error_trace}")  # Log detallado
        
        # Actualizar el estado del pago con el error
        error_msg = str(e)
        pago.status = 'rejected'
        pago.status_detail = (error_msg[:47] + '...') if len(error_msg) > 50 else error_msg
        pago.save(update_fields=['status', 'status_detail'])
        
        # Redirigir a la página de error con el ID del pago
        return redirect('payments:pago_error', pago_id=pago.id)


@login_required
def procesar_pago_efectivo(request, reserva_id):
    from django.contrib import messages
    from django.utils import timezone
    
    reserva = get_object_or_404(Reserva, id=reserva_id, reservador__usuario=request.user)
    
    try:
        # Actualizar el estado de la reserva a 'POR PAGAR'
        reserva.estado = 'POR PAGAR'
        reserva.save(update_fields=['estado', 'fecha_actualizacion'])
        
        # Calcular el monto total manualmente
        total_cover = reserva.cantidad_sillas * (reserva.bar.valor_cover if hasattr(reserva.bar, 'valor_cover') else 0)
        total_bebidas = sum(bebida.subtotal for bebida in reserva.bebidas_reserva.all())
        monto_total = total_cover + total_bebidas
        
        # Obtener o crear el método de pago en efectivo
        metodo_pago, _ = MetodoPago.objects.get_or_create(
            nombre='EFECTIVO',
            defaults={
                'activo': True,
                'es_online': False
            }
        )
        
        # Crear registro de pago pendiente
        pago = Pago.objects.create(
            reserva=reserva,
            monto=monto_total,
            metodo_pago=metodo_pago,
            status='pending',
            moneda='COP',
            status_detail='Pendiente de pago en efectivo en el establecimiento.'
        )
        
        # Guardar el ID del usuario en la sesión para mantener la sesión activa
        request.session['user_id'] = request.user.id
        request.session.modified = True
        
        messages.success(request, 'Pago en efectivo registrado correctamente.')
        
        # Redirigir a la confirmación de pago en efectivo
        return redirect('payments:confirmacion_efectivo', pago_id=pago.id)
        
    except Exception as e:
        messages.error(request, f'Error al procesar el pago en efectivo: {str(e)}')
        return redirect('reservations:reserva_detail', pk=reserva.id)

def pago_exitoso(request, pago_id):
    """Vista que se muestra cuando el pago es exitoso"""
    try:
        # Obtener el pago por ID sin verificar el usuario primero
        pago = get_object_or_404(Pago, id=pago_id)
        
        # Intentar restaurar la sesión del usuario si no está autenticado
        if not request.user.is_authenticated and 'user_id' in request.session:
            from django.contrib.auth import login
            from django.contrib.auth import get_user_model
            User = get_user_model()
            try:
                user = User.objects.get(id=request.session['user_id'])
                user.backend = 'django.contrib.auth.backends.ModelBackend'  # Especificar el backend de autenticación
                login(request, user)
                print(f"Sesión restaurada para el usuario {user.id}")
            except User.DoesNotExist:
                print(f"Usuario {request.session.get('user_id')} no encontrado")
        
        # Verificar permisos
        if request.user.is_authenticated and pago.reserva.reservador.usuario != request.user:
            raise Http404("No tienes permiso para ver este pago")
            
        # Verificar si el pago ya está aprobado
        if pago.status != 'approved':
            now = timezone.now()
            pago.status = 'approved'
            pago.fecha_actualizacion = now
            pago.fecha_aprobacion = now  # Establecer la fecha de aprobación
            pago.status_detail = 'Pago aprobado'
            
            # Actualizar el estado de la reserva
            reserva = pago.reserva
            reserva.estado = 'ACTIVA'
            reserva.save()
            pago.save()
            
            print(f"Pago {pago_id} marcado como APROBADO y reserva actualizada a ACTIVA")
        
        return render(request, 'payments/pago_exitoso.html', {
            'pago': pago,
            'reserva': pago.reserva
        })
        
    except Exception as e:
        print(f"Error en pago_exitoso: {str(e)}")
        raise

def pago_pendiente(request, pago_id):
    """Vista que se muestra cuando el pago está pendiente"""
    # Obtener el pago por ID sin verificar el usuario primero
    pago = get_object_or_404(Pago, id=pago_id)
    
    # Intentar restaurar la sesión del usuario si no está autenticado
    if not request.user.is_authenticated and 'user_id' in request.session:
        from django.contrib.auth import login
        from django.contrib.auth import get_user_model
        User = get_user_model()
        try:
            user = User.objects.get(id=request.session['user_id'])
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
        except (User.DoesNotExist, KeyError):
            pass
    
    # Verificar que sea el dueño de la reserva si el usuario está autenticado
    if request.user.is_authenticated and pago.reserva.reservador.usuario != request.user:
        raise Http404("No tienes permiso para ver este pago")
    
    pago.status = 'pending'
    pago.status_detail = 'Esperando confirmación del pago.'
    pago.fecha_actualizacion = timezone.now()
    pago.save()
    
    return render(request, 'payments/pago_pendiente.html', {
        'pago': pago,
        'reserva': pago.reserva
    })

def confirmacion_efectivo(request, pago_id):
    """Vista que muestra la confirmación de pago en efectivo"""
    try:
        # Obtener el pago por ID sin verificar el usuario primero
        pago = get_object_or_404(Pago, id=pago_id)
        
        # Intentar restaurar la sesión del usuario si no está autenticado
        if not request.user.is_authenticated and 'user_id' in request.session:
            from django.contrib.auth import login
            from django.contrib.auth import get_user_model
            User = get_user_model()
            try:
                user = User.objects.get(id=request.session['user_id'])
                login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            except (User.DoesNotExist, KeyError):
                pass
        
        # Verificar que el usuario sea el dueño de la reserva
        if request.user.is_authenticated and pago.reserva.reservador.usuario != request.user:
            raise Http404("No tienes permiso para ver esta confirmación")
        elif not request.user.is_authenticated:
            # Si después de intentar restaurar la sesión el usuario sigue sin autenticarse
            return redirect('account_login')
        
        return render(request, 'payments/confirmacion_efectivo.html', {
            'pago': pago,
            'reserva': pago.reserva
        })
        
    except Exception as e:
        messages.error(request, f'Error al cargar la confirmación: {str(e)}')
        return redirect('core:home')

def pago_error(request, pago_id):
    """Vista que se muestra cuando hay un error en el pago"""
    try:
        # Obtener el pago por ID sin verificar el usuario primero
        pago = get_object_or_404(Pago, id=pago_id)
        
        # Manejo de sesión y autenticación
        user_authenticated = request.user.is_authenticated
        
        if not user_authenticated and 'user_id' in request.session:
            from django.contrib.auth import login
            from django.contrib.auth import get_user_model
            User = get_user_model()
            try:
                user = User.objects.get(id=request.session['user_id'])
                user.backend = 'django.contrib.auth.backends.ModelBackend'
                login(request, user)
                user_authenticated = True
                request.session.modified = True  # Asegurar que la sesión se guarde
            except (User.DoesNotExist, KeyError) as e:
                print(f"Error al restaurar sesión: {str(e)}")
        
        # Verificar permisos si el usuario está autenticado
        if user_authenticated and pago.reserva.reservador.usuario.id != request.user.id:
            raise Http404("No tienes permiso para ver este pago")
            
        # Actualizar el estado del pago
        pago.status = 'rejected'
        pago.status_detail = 'Error en el proceso de pago.'
        pago.fecha_actualizacion = timezone.now()
        
        # Actualizar el estado de la reserva
        reserva = pago.reserva
        reserva.estado = 'PENDIENTE_POR_PAGO'  # O el estado que corresponda en tu lógica de negocio
        reserva.save()
        pago.save()
        
        print(f"Pago {pago_id} marcado como RECHAZADO y reserva actualizada a PENDIENTE_POR_PAGO")
    except Exception as e:
        print(f"Error en pago_error: {str(e)}")
        raise
    
    return render(request, 'payments/pago_error.html', {
        'pago': pago,
        'reserva': pago.reserva
    })

@csrf_exempt
@require_http_methods(["GET", "POST"])
def webhook_mercado_pago(request):
    """Webhook para recibir notificaciones de Mercado Pago"""
    print("\n=== Webhook recibido de Mercado Pago ===")
    print(f"Método: {request.method}")
    print(f"Headers: {dict(request.headers)}")
    print(f"Body: {request.body.decode('utf-8')}")
    
    if request.method == 'GET':
        # Manejar verificación de URL
        topic = request.GET.get('topic', '').lower()
        if topic == 'payment':
            payment_id = request.GET.get('id')
            print(f"Notificación GET recibida - Payment ID: {payment_id}")
            return JsonResponse({'status': 'ok'}, status=200)
        return JsonResponse({'status': 'ok'}, status=200)
    
    try:
        # Manejar diferentes formatos de notificación
        if request.content_type == 'application/json':
            data = json.loads(request.body)
            print("\nDatos recibidos en webhook (JSON):")
            print(json.dumps(data, indent=2, ensure_ascii=False))
            
            if 'action' in data and data['action'] == 'payment.updated':
                payment_id = data['data']['id']
                print(f"\nNotificación de pago actualizado - ID: {payment_id}")
            else:
                payment_id = data.get('data', {}).get('id')
        else:
            # Manejar datos de formulario (application/x-www-form-urlencoded)
            data = request.POST.dict()
            print("\nDatos recibidos en webhook (formulario):")
            print(data)
            payment_id = data.get('data[id]')
        
        if not payment_id:
            return JsonResponse({'status': 'error', 'message': 'No payment ID provided'}, status=400)
        
        # Obtener el pago de Mercado Pago
        sdk = get_mp_client()
        payment = sdk.payment().get(payment_id)['response']
        
        # Buscar el pago en nuestra base de datos
        try:
            # Primero intentar por payment_id
            pago = Pago.objects.get(payment_id=payment_id)
        except Pago.DoesNotExist:
            # Si no se encuentra por payment_id, intentar por external_reference
            external_reference = payment.get('external_reference')
            if external_reference:
                try:
                    pago = Pago.objects.get(id=int(external_reference))
                    pago.payment_id = payment_id
                    pago.save(update_fields=['payment_id'])
                except (Pago.DoesNotExist, ValueError):
                    # Si no se encuentra por external_reference, intentar por preference_id
                    preference_id = payment.get('preference_id')
                    if preference_id:
                        pago = Pago.objects.get(preference_id=preference_id)
                        pago.payment_id = payment_id
                        pago.save(update_fields=['payment_id'])
                    else:
                        return JsonResponse({'status': 'error', 'message': 'Payment not found'}, status=404)
            else:
                return JsonResponse({'status': 'error', 'message': 'Payment not found'}, status=404)
        
        # Actualizar el estado del pago
        status = payment.get('status')
        pago.status = status
        pago.fecha_actualizacion = timezone.now()
        
        # Guardar el payment_id si no estaba establecido
        if not pago.payment_id and payment_id:
            pago.payment_id = payment_id
        
        if status == 'approved':
            now = timezone.now()
            pago.fecha_aprobacion = now  # Establecer la fecha de aprobación
            pago.status_detail = 'Pago aprobado por Mercado Pago'
            # Actualizar el estado de la reserva a ACTIVA
            reserva = pago.reserva
            reserva.estado = 'ACTIVA'
            reserva.save()
            print(f"Reserva {reserva.id} actualizada a estado ACTIVA")
            pago.save()
            print(f"Pago {pago.id} actualizado con fecha de aprobación: {now}")
            print(f"Pago {payment_id} aprobado y reserva actualizada")
        elif status == 'pending':
            pago.status_detail = 'Pendiente de confirmación por Mercado Pago'
        elif status in ['rejected', 'cancelled']:
            pago.status_detail = f'Pago {status} por Mercado Pago'
        elif status == 'refunded':
            pago.status_detail = 'Pago reembolsado'
            # Si se reembolsa, podemos cambiar el estado de la reserva
            reserva = pago.reserva
            reserva.estado = 'CANCELADA'  # O el estado que corresponda en tu lógica de negocio
            reserva.save()
            print(f"Reserva {reserva.id} actualizada a estado CANCELADA por reembolso")
        
        pago.status_detail = payment.get('status_detail', '')
        pago.fecha_actualizacion = timezone.now()
        pago.save()
        
        return JsonResponse({'status': 'success'})
    except json.JSONDecodeError as e:
        error_msg = f"Error decodificando JSON en webhook: {str(e)}"
        print(f"\n{error_msg}")
        return JsonResponse({'status': 'error', 'message': 'Invalid JSON'}, status=400)
    except Exception as e:
        import traceback
        error_trace = traceback.format_exc()
        print(f"\nError en webhook_mercado_pago: {str(e)}")
        print(f"Traceback: {error_trace}")
        
        # Registrar el error en el log del servidor
        logger = logging.getLogger(__name__)
        logger.error(f"Error en webhook_mercado_pago: {str(e)}\n{error_trace}")
        
        return JsonResponse(
            {'status': 'error', 'message': 'Internal server error'}, 
            status=500
        )
