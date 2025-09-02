from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView, View
from django.urls import reverse_lazy
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CategoriaEvento, Evento
from bars.models import GestorBar
from .forms import EventoForm

# Vistas para CategoriaEvento
class CategoriaEventoListView(ListView):
    model = CategoriaEvento
    template_name = 'events/categoria_evento_list.html'
    context_object_name = 'categoria_evento_list'

class CategoriaEventoCreateView(CreateView):
    model = CategoriaEvento
    template_name = 'events/categoria_evento_form.html'
    fields = ['nombre', 'descripcion']
    success_url = reverse_lazy('events:categoria_list')

class CategoriaEventoDetailView(DetailView):
    model = CategoriaEvento
    template_name = 'events/categoria_evento_detail.html'
    context_object_name = 'categoria_evento'

class CategoriaEventoUpdateView(UpdateView):
    model = CategoriaEvento
    template_name = 'events/categoria_evento_form.html'
    fields = ['nombre', 'descripcion']
    success_url = reverse_lazy('events:categoria_list')

class CategoriaEventoDeleteView(DeleteView):
    model = CategoriaEvento
    template_name = 'events/categoria_evento_confirm_delete.html'
    success_url = reverse_lazy('events:categoria_list')

# Vistas para Evento
class EventoListView(ListView):
    model = Evento
    template_name = 'events/gestor/evento_list.html'
    context_object_name = 'evento_list'
    
    
    def get_queryset(self):
        # Actualizar estados antes de mostrar la lista
        eventos = super().get_queryset()
        for evento in eventos:
            evento.actualizar_estado()
        return eventos
    
    def get_queryset(self):
        queryset = Evento.objects.filter(bar__usuario=self.request.user)
        
        # Filtro por estado
        estado = self.request.GET.get('estado')
        if estado:
            queryset = queryset.filter(estado=estado)
            
        # Filtro por búsqueda de nombre
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(nombre__icontains=search)
            
        # Filtro por rango de precios
        precio_min = self.request.GET.get('precio_min')
        precio_max = self.request.GET.get('precio_max')
        if precio_min:
            queryset = queryset.filter(precio_entrada__gte=precio_min)
        if precio_max:
            queryset = queryset.filter(precio_entrada__lte=precio_max)
            
        # Ordenamiento
        orden = self.request.GET.get('orden', 'fecha_asc')
        if orden == 'fecha_asc':
            queryset = queryset.order_by('fecha_inicio')
        elif orden == 'fecha_desc':
            queryset = queryset.order_by('-fecha_inicio')
        elif orden == 'precio_asc':
            queryset = queryset.order_by('precio_entrada')
        elif orden == 'precio_desc':
            queryset = queryset.order_by('-precio_entrada')
            
        return queryset
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Agregar los parámetros de filtro al contexto para mantenerlos en los enlaces de paginación
        context['filtros'] = {
            'estado': self.request.GET.get('estado', ''),
            'search': self.request.GET.get('search', ''),
            'precio_min': self.request.GET.get('precio_min', ''),
            'precio_max': self.request.GET.get('precio_max', ''),
            'orden': self.request.GET.get('orden', 'fecha_asc'),
        }
        return context

class EventoCreateView(LoginRequiredMixin, CreateView):
    model = Evento
    form_class = EventoForm  # Usa el formulario personalizado
    template_name = 'events/gestor/crear-evento-gestor.html'
    success_url = reverse_lazy('events:evento_list')

    def form_valid(self, form):
        if hasattr(self.request.user, 'gestorbar'):
            form.instance.bar = self.request.user.gestorbar
            form.instance.estado = 'ACTIVO'  # Establece el estado por defecto
            return super().form_valid(form)
        form.add_error(None, "No tiene permisos para crear eventos.")
        return self.form_invalid(form)

class EventoDetailView(DetailView):
    model = Evento
    context_object_name = 'evento'
    
    def get_template_names(self):
        # Usar una plantilla diferente si el usuario es un reservador
        if hasattr(self.request.user, 'reservador'):
            return ['events/reservador/detalle_evento.html']
        return ['events/gestor/evento_detail.html']

class EventoUpdateView(LoginRequiredMixin, UpdateView):
    model = Evento
    template_name = 'events/gestor/editar-evento-gestor.html'
    success_url = reverse_lazy('events:evento_list')

    def get_form_class(self):
        # Usa el formulario con el campo estado para edición
        class EventoUpdateForm(EventoForm):
            class Meta(EventoForm.Meta):
                fields = EventoForm.Meta.fields + ['estado']
        
        return EventoUpdateForm

    def get_queryset(self):
        # Asegura que solo el dueño del bar pueda editar el evento
        return Evento.objects.filter(bar__usuario=self.request.user)

class EventoDeleteView(DeleteView):
    model = Evento
    template_name = 'events/evento_confirm_delete.html'
    success_url = reverse_lazy('events:evento_list')


class EventoCancelView(LoginRequiredMixin, View):
    """
    View para cancelar un evento cambiando su estado a CANCELADO
    """
    def post(self, request, *args, **kwargs):
        evento = get_object_or_404(Evento, pk=self.kwargs['pk'])
        
        # Verificar que el usuario es el dueño del bar del evento
        if not hasattr(request.user, 'gestorbar') or evento.bar != request.user.gestorbar:
            messages.error(request, 'No tiene permiso para cancelar este evento.')
            return redirect('events:evento_list')
        
        # Cambiar el estado a CANCELADO
        if evento.estado == 'ACTIVO':
            evento.estado = 'CANCELADO'
            evento.save(update_fields=['estado'])
            messages.success(request, 'El evento ha sido cancelado exitosamente.')
        else:
            messages.warning(request, 'Solo se pueden cancelar eventos que estén activos.')
        
        return redirect('events:evento_list')


# Vista que devuelve datos de eventos para el dashboard del gestor de bar.
@login_required
@require_http_methods(["GET"])
@csrf_exempt  # Only for testing, remove in production or handle CSRF properly
def dashboard_eventos_data(request):
    """Vista para obtener datos de estadísticas de eventos"""
    import logging
    logger = logging.getLogger(__name__)
    from django.db.models import Count, Avg, Sum, Q, F
    from django.utils import timezone
    from django.http import JsonResponse
    from django.db.models.functions import TruncDate
    from decimal import Decimal
    import json
    
    logger.info("=== Parámetros de la petición ===")
    logger.info(f"Días: {request.GET.get('days', 30)}")
    logger.info(f"Bar ID: {request.GET.get('bar_id', 'No especificado')}")
    
    try:
        # Obtener parámetros de la solicitud
        days_param = request.GET.get('days', '30')
        bar_id = request.GET.get('bar_id')
        
        # Crear el queryset base
        eventos = Evento.objects.all()
        
        # Filtrar por bar si se especifica
        if bar_id:
            eventos = eventos.filter(bar_id=bar_id)
            
        # Aplicar filtro de tiempo si no es 'all' o 'all_time' no está en los parámetros
        all_time = request.GET.get('all_time', 'false').lower() == 'true' or days_param.lower() == 'all'
        
        if not all_time:
            try:
                days = int(days_param) if days_param.isdigit() else 30
                end_date = timezone.now()
                start_date = end_date - timezone.timedelta(days=days)
                eventos = eventos.filter(fecha_inicio__range=(start_date, end_date))
                logger.info(f"Filtrando eventos desde {start_date} hasta {end_date}")
            except (ValueError, TypeError) as e:
                logger.error(f"Error al procesar el parámetro 'days': {e}")
                days = 30
                end_date = timezone.now()
                start_date = end_date - timezone.timedelta(days=days)
                eventos = eventos.filter(fecha_inicio__range=(start_date, end_date))
        else:
            logger.info("Mostrando todos los eventos (sin filtro de tiempo)")
            # Para el caso de 'all_time', no aplicamos filtro de fechas
            start_date = eventos.aggregate(min_date=models.Min('fecha_inicio'))['min_date']
            end_date = timezone.now()
            days = (end_date - start_date).days if start_date else 1  # Evitar división por cero
        
        # Calcular métricas principales
        total_eventos = eventos.count()
        
        # Eventos activos con conteo de reservas
        eventos_activos = eventos.filter(estado='ACTIVO').annotate(
            num_reservas=Count('reserva', filter=Q(reserva__estado='CONFIRMADA'))
        ).order_by('-num_reservas')
        
        # Preparar datos de eventos activos
        eventos_activos_data = [
            {
                'id': evento.id,
                'nombre': evento.nombre,
                'estado': evento.get_estado_display(),
                'num_reservas': evento.num_reservas,
                'fecha_inicio': evento.fecha_inicio.strftime('%Y-%m-%d %H:%M')
            }
            for evento in eventos_activos
        ]
        
        # Estadísticas de categorías con distribución de estados
        categorias_data = eventos.values('categoria__nombre').annotate(
            total=Count('id'),
            activos=Count('id', filter=Q(estado='ACTIVO')),
            finalizados=Count('id', filter=Q(estado='FINALIZADO')),
            cancelados=Count('id', filter=Q(estado='CANCELADO'))
        ).order_by('-total')
        
        # Calcular porcentajes para cada categoría
        for categoria in categorias_data:
            total_cat = categoria['total']
            if total_cat > 0:
                categoria['activos_porc'] = round((categoria['activos'] / total_cat) * 100, 1)
                categoria['finalizados_porc'] = round((categoria['finalizados'] / total_cat) * 100, 1)
                categoria['cancelados_porc'] = round((categoria['cancelados'] / total_cat) * 100, 1)
            else:
                categoria.update({
                    'activos_porc': 0,
                    'finalizados_porc': 0,
                    'cancelados_porc': 0
                })
        
        # Eventos por estado (para gráfico circular)
        eventos_por_estado = eventos.values('estado').annotate(
            total=Count('id'),
            porcentaje=Count('id') * 100.0 / total_eventos if total_eventos > 0 else 0
        ).order_by('-total')
        
        # Eventos por categoría (simplificado para gráfico)
        eventos_por_categoria = eventos.values(
            'categoria__nombre', 
            'categoria_id'
        ).annotate(
            total=Count('id'),
            porcentaje=Count('id') * 100.0 / total_eventos if total_eventos > 0 else 0
        ).order_by('-total')
        
        # Estadísticas de ingresos
        ingresos_por_evento = eventos.aggregate(
            total_ingresos=Sum('precio_entrada')
        )
        
        # Eventos por día para el gráfico
        eventos_por_dia = eventos.annotate(
            fecha=TruncDate('fecha_inicio')
        ).values('fecha').annotate(
            total=Count('id'),
            ingresos=Sum('precio_entrada')
        ).order_by('fecha')
        
        # Preparar datos para el gráfico
        fechas = []
        contador_eventos = []
        ingresos_diarios = []
        
        if all_time and start_date:
            # Para el caso de 'all_time', agrupar por mes
            eventos_por_mes = eventos.annotate(
                mes=TruncDate('fecha_inicio', 'month')
            ).values('mes').annotate(
                total=Count('id'),
                ingresos=Sum('precio_entrada')
            ).order_by('mes')
            
            # Rellenar todos los meses del período
            current_date = start_date.replace(day=1).date()
            end_date_date = end_date.replace(day=1).date()
            
            while current_date <= end_date_date:
                fecha_str = current_date.strftime('%Y-%m')
                evento_mes = next((e for e in eventos_por_mes if e['mes'].date() == current_date), None)
                
                fechas.append(fecha_str)
                contador_eventos.append(evento_mes['total'] if evento_mes else 0)
                ingresos_diarios.append(float(evento_mes['ingresos']) if evento_mes and evento_mes['ingresos'] else 0.0)
                
                # Pasar al primer día del mes siguiente
                if current_date.month == 12:
                    current_date = current_date.replace(year=current_date.year + 1, month=1)
                else:
                    current_date = current_date.replace(month=current_date.month + 1)
        else:
            # Para rangos de tiempo específicos, mostrar por día
            current_date = start_date.date()
            end_date_date = end_date.date()
            
            while current_date <= end_date_date:
                fecha_str = current_date.strftime('%Y-%m-%d')
                evento_dia = next((e for e in eventos_por_dia if e['fecha'] == current_date), None)
                
                fechas.append(fecha_str)
                contador_eventos.append(evento_dia['total'] if evento_dia else 0)
                ingresos_diarios.append(float(evento_dia['ingresos']) if evento_dia and evento_dia['ingresos'] else 0.0)
                
                current_date += timezone.timedelta(days=1)
        
        # Mostrar resumen en consola
        logger.info("\n=== Resumen de estadísticas de eventos ===")
        if all_time and start_date:
            logger.info("Rango de fechas: Todos los tiempos")
        else:
            logger.info(f"Rango de fechas: {start_date.strftime('%Y-%m-%d')} a {end_date.strftime('%Y-%m-%d')}")
        
        logger.info(f"Total de eventos: {total_eventos}")
        logger.info(f"Ingresos totales: ${ingresos_por_evento['total_ingresos'] or 0:.2f}")
        
        logger.info("\n=== Eventos por estado ===")
        for estado in eventos_por_estado:
            logger.info(f"{estado['estado']}: {estado['total']} ({estado['porcentaje']:.1f}%)")
            
        logger.info("\n=== Eventos por categoría ===")
        for cat in eventos_por_categoria:
            logger.info(f"{cat['categoria__nombre']}: {cat['total']} ({cat['porcentaje']:.1f}%)")
            
        logger.info("\n=== Métricas ===")
        if all_time and start_date:
            avg_events = total_eventos / (days if days > 0 else 1)
            logger.info(f"Promedio mensual de eventos: {round(avg_events, 1)}")
        else:
            logger.info(f"Promedio diario de eventos: {round(total_eventos / (days if days > 0 else 1), 1)}")
        
        avg_income = (ingresos_por_evento['total_ingresos'] / total_eventos) if total_eventos > 0 else 0
        logger.info(f"Ingreso promedio por evento: ${avg_income:.2f}")
        
        logger.info(f"\n=== Eventos activos ===")
        for evento in eventos_activos_data:
            logger.info(f"{evento['nombre']}: {evento['num_reservas']} reservas (Estado: {evento['estado']})")
        
        # Preparar datos para la respuesta
        response_data = {
            'status': 'success',
            'data': {
                'total_eventos': total_eventos,
                'ingresos_totales': float(ingresos_por_evento.get('total_ingresos', 0) or 0),
                'eventos_por_estado': list(eventos_por_estado),
                'eventos_por_categoria': list(eventos_por_categoria),
                'eventos_activos': list(eventos_activos_data),
                'categorias': [
                    {
                        'id': cat['categoria_id'],
                        'nombre': cat['categoria__nombre'] or 'Sin categoría',
                        'total': cat['total'],
                        'porcentaje': cat['total'] * 100.0 / total_eventos if total_eventos > 0 else 0
                    } for cat in eventos_por_categoria
                ],
                'categorias_estadisticas': [
                    {
                        'categoria__nombre': cat['categoria__nombre'] or 'Sin categoría',
                        'total': cat['total'],
                        'activos': cat['activos'],
                        'finalizados': cat['finalizados'],
                        'cancelados': cat['cancelados'],
                        'activos_porc': cat['activos_porc'],
                        'finalizados_porc': cat['finalizados_porc'],
                        'cancelados_porc': cat['cancelados_porc']
                    } for cat in categorias_data
                ],
                'evolution_data': {
                    'labels': fechas if 'fechas' in locals() else [],
                    'datasets': [
                        {
                            'label': 'Número de eventos',
                            'data': contador_eventos if 'contador_eventos' in locals() else [],
                            'borderColor': 'rgba(54, 162, 235, 1)',
                            'backgroundColor': 'rgba(54, 162, 235, 0.1)',
                            'tension': 0.3,
                            'yAxisID': 'y'
                        },
                        {
                            'label': 'Ingresos',
                            'data': ingresos_diarios if 'ingresos_diarios' in locals() else [],
                            'borderColor': 'rgba(75, 192, 192, 1)',
                            'backgroundColor': 'rgba(75, 192, 192, 0.1)',
                            'borderDash': [5, 5],
                            'tension': 0.3,
                            'yAxisID': 'y1'
                        }
                    ]
                },
                'metricas': {
                    'promedio_eventos_diarios': round(total_eventos / int(days_param) if days_param.isdigit() and int(days_param) > 0 else total_eventos, 1),
                    'tasa_ocupacion_promedio': 0,  # Podrías calcular esto si tienes datos de asistencia
                    'ingreso_promedio_por_evento': float(ingresos_por_evento.get('total_ingresos', 0) / total_eventos) if total_eventos > 0 else 0
                },
                'rango_fechas': {
                    'inicio': start_date.strftime('%Y-%m-%d') if 'start_date' in locals() else 'Todo el tiempo',
                    'fin': end_date.strftime('%Y-%m-%d') if 'end_date' in locals() else 'Actual',
                    'dias': days_param.lower() == 'all' and 'Todos los tiempos' or days_param
                }
            }
        }
        
        return JsonResponse(response_data)
    
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse({
            'status': 'error',
            'message': str(e),
            'traceback': traceback.format_exc()
        }, status=500)
    
    

