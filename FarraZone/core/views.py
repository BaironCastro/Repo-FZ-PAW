from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import get_user_model, login
from django.http import JsonResponse
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import views as auth_views
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from reservations.models import Reserva
from drinks.models import TipoBebida, Marca, BebidaBar
from events.models import Evento
from bars.models import GestorBar
from django.utils import timezone
from datetime import timedelta, datetime
from django.db.models import Q
from bars.models import Localidad, TipoMusica
from django.shortcuts import render

def get_next_wednesday():
    """Returns the date of the next Wednesday"""
    today = timezone.now().date()
    days_ahead = 2 - today.weekday()  # 2 represents Wednesday (0 is Monday)
    if days_ahead <= 0:  # If today is Wednesday or after, get next week's Wednesday
        days_ahead += 7
    return today + timedelta(days=days_ahead)

@login_required
@user_passes_test(lambda u: hasattr(u, 'reservador'))
def reservador_home(request):
    """
    Home principal para reservadores
    """
    now = timezone.localtime(timezone.now())  # Convertir a la zona horaria local
    today_start = timezone.make_aware(
        timezone.datetime.combine(now.date(), timezone.datetime.min.time())
    )
    today_end = timezone.make_aware(
        timezone.datetime.combine(now.date(), timezone.datetime.max.time())
    )
    
    # Obtener eventos activos (que no han terminado) - para el carrusel principal
    eventos_activos = Evento.objects.filter(
        estado='ACTIVO',
        fecha_fin__gt=now
    ).select_related('bar').order_by('fecha_inicio')[:10]
    
    # Obtener eventos que están activos hoy
    eventos_hoy = Evento.objects.filter(
        estado='ACTIVO',
        fecha_inicio__lte=today_end,
        fecha_fin__gte=now
    ).select_related('bar').order_by('fecha_inicio')
    
    # Obtener eventos próximos (desde mañana en adelante)
    eventos_proximos = Evento.objects.filter(
        estado='ACTIVO',
        fecha_inicio__gt=today_end
    ).select_related('bar').order_by('fecha_inicio')
    
    # Agrupar eventos próximos en grupos de 3 para el carrusel
    eventos_proximos_grupos = [eventos_proximos[i:i + 3] for i in range(0, len(eventos_proximos), 3)]
    
    # Obtener todas las localidades
    localidades = Localidad.objects.all().order_by('localidad')
    
    # Obtener todos los tipos de música
    tipos_musica = TipoMusica.objects.all().order_by('tipo')
    
    # Obtener los bares ordenados alfabéticamente por nombre
    bares_list = GestorBar.objects.all().order_by('nombre_bar')
    
    # Configurar la paginación
    page = request.GET.get('page', 1)
    paginator = Paginator(bares_list, 8)  # Muestra 8 bares por página
    
    try:
        bares = paginator.page(page)
    except PageNotAnInteger:
        bares = paginator.page(1)
    except EmptyPage:
        bares = paginator.page(paginator.num_pages)
    
    context = {
        'eventos_activos': eventos_activos,
        'eventos_hoy': eventos_hoy,
        'eventos_proximos_grupos': eventos_proximos_grupos,
        'bares': bares,
        'localidades': localidades,
        'tipos_musica': tipos_musica,
        'reservador': request.user.reservador,  # Añadir el objeto reservador al contexto
    }
    
    return render(request, 'core/reservador/home-reservador.html', context)

@login_required
@user_passes_test(lambda u: hasattr(u, 'gestorbar'))
def gestor_home(request):
    """
    Home principal para gestores de bares
    """
    print("Redirigiendo a gestor_home")  # Mensaje de depuración
    return render(request, 'core/gestor/home-gestorbar.html')

def homepage(request):
    """
    Página principal de FarraZone
    """
    # Si el usuario está autenticado, redirigir al home específico
    if request.user.is_authenticated:
        try:
            if hasattr(request.user, 'reservador'):
                return redirect('core:reservador_home')
            elif hasattr(request.user, 'gestorbar'):
                return redirect('core:gestor_home')
        except AttributeError:
            # Si hay un error al acceder al usuario (por ejemplo, si no tiene perfil)
            pass
    
    # Si no está autenticado o hay error, mostrar la página principal
    return render(request, 'core/reservador/homepage-reservador.html')

@user_passes_test(lambda u: not u.is_authenticated)
def homepage_gestorBar(request):
    """
    Página principal para gestores de bar (sin login)
    """
    return render(request, 'core/gestor/homepage-GestorBar.html')

@user_passes_test(lambda u: not u.is_authenticated)
def login_gestorBar(request):
    """
    Vista de login específica para gestores de bar
    """
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if hasattr(user, 'gestorbar'):
                return redirect('core:gestor_home')
            else:
                return redirect('core:homepage_gestorBar')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/gestor/login_gestorBar.html', {'form': form})

@login_required
def verificar_tipo_usuario(request):
    """
    Vista para verificar el tipo de usuario actual
    """
    user = request.user
    try:
        tipo_usuario = user.usuario.tipo_usuario.tipo
    except:
        tipo_usuario = "No tiene tipo de usuario"
    
    return JsonResponse({
        'email': user.email,
        'tipo_usuario': tipo_usuario
    })


@login_required
def dashboard(request):
    """
    Vista del dashboard para gestores de bar
    """
    gestor = request.user.gestorbar
    # Obtener la fecha actual en la zona horaria configurada
    hoy = timezone.localtime(timezone.now()).date()
    # Asegurarse de que las fechas de la semana sean timezone-aware
    inicio_semana = hoy - timedelta(days=hoy.weekday())  # Lunes de esta semana
    fin_semana = inicio_semana + timedelta(days=6)  # Domingo de esta semana
    
    print(f"Fecha actual (local): {hoy}")
    print(f"Inicio semana: {inicio_semana}, Fin semana: {fin_semana}")
    
    # Obtener estadísticas
    total_reservas = Reserva.objects.filter(bar=gestor).count()
    reservas_pendientes = Reserva.objects.filter(bar=gestor, estado='PENDIENTE').count()
    reservas_hoy = Reserva.objects.filter(bar=gestor, dia_reserva__date=hoy).count()
    reservas_semana = Reserva.objects.filter(
        bar=gestor, 
        dia_reserva__date__range=[inicio_semana, fin_semana]
    ).count()
    total_ventas = 0  # Inicializado a 0
    
    return render(request, 'core/gestor/dashboard-gestorBar.html', {
        'gestor': gestor,
        'total_reservas': total_reservas,
        'reservas_pendientes': reservas_pendientes,
        'reservas_hoy': reservas_hoy,
        'reservas_semana': reservas_semana,
        'total_ventas': total_ventas,
        'hoy': hoy.strftime('%d/%m/%Y'),
        'inicio_semana': inicio_semana.strftime('%d/%m/%Y'),
        'fin_semana': fin_semana.strftime('%d/%m/%Y')
    }) 

@login_required
@user_passes_test(lambda u: hasattr(u, 'reservador'))
def filtros_reservador(request):
    """
    Vista para mostrar resultados de búsqueda con filtros aplicados
    """
    # Obtener parámetros de búsqueda
    busqueda = request.GET.get('busqueda', '').strip()
    localidad = request.GET.get('localidad', '').strip()
    musica = request.GET.get('musica', '').strip()
    tipo = request.GET.get('tipo', '').strip()
    precio_max = request.GET.get('precio', '4')
    
    # Convertir el precio a un valor numérico
    try:
        precio_max = int(precio_max)
        # Mapear el rango 0-4 a valores de precio reales
        precios = [0, 10000, 30000, 50000, 100000]  # Usamos un número grande en lugar de float('inf')
        precio_max_real = precios[precio_max] if 0 <= precio_max < len(precios) else 100000
    except (ValueError, IndexError):
        precio_max_real = 100000  # Número grande en lugar de float('inf')
    
    # Obtener bar_id del parámetro de consulta si existe
    bar_id = request.GET.get('bar_id')
    
    # Consultas base
    bares = GestorBar.objects.all()
    eventos = Evento.objects.filter(estado='ACTIVO', fecha_fin__gt=timezone.now())
    
    # Filtrar por bar_id si está presente
    if bar_id:
        try:
            bar = GestorBar.objects.get(id=bar_id)
            bares = bares.filter(id=bar_id)
            eventos = eventos.filter(bar=bar)
            # Si se filtra por bar_id, forzamos el tipo a 'evento' para mostrar solo eventos de ese bar
            tipo = 'evento'
        except GestorBar.DoesNotExist:
            pass
    
    # Aplicar filtros a bares
    if busqueda:
        bares = bares.filter(
            Q(nombre_bar__icontains=busqueda) | 
            Q(descripcion__icontains=busqueda)
        )
    
    if localidad:
        bares = bares.filter(ubicacion__localidad__localidad__iexact=localidad)
    
    if musica:
        bares = bares.filter(tipo_musica__tipo__iexact=musica)
    
    bares = bares.filter(valor_cover__lte=precio_max_real)
    
    # Aplicar filtros a eventos
    if busqueda:
        eventos = eventos.filter(
            Q(nombre__icontains=busqueda) | 
            Q(descripcion__icontains=busqueda) |
            Q(bar__nombre_bar__icontains=busqueda)
        )
    
    if localidad:
        eventos = eventos.filter(bar__ubicacion__localidad__localidad__iexact=localidad)
    
    if musica:
        # Usamos el campo categoria en lugar de tipo_musica
        eventos = eventos.filter(categoria__nombre__iexact=musica)
    
    eventos = eventos.filter(precio_entrada__lte=precio_max_real)
    
    # Filtrar por tipo si está especificado
    if tipo == 'bar':
        eventos = eventos.none()
    elif tipo == 'evento':
        bares = bares.none()
    
    # Ordenar resultados
    bares = bares.order_by('nombre_bar')
    eventos = eventos.order_by('fecha_inicio')
    
    # Obtener todas las localidades y tipos de música para los filtros
    localidades = Localidad.objects.all().order_by('localidad')
    tipos_musica = TipoMusica.objects.all().order_by('tipo')
    
    # Pasar los filtros actuales al contexto para mantenerlos en la plantilla
    filtros = {
        'busqueda': busqueda,
        'localidad': localidad,
        'musica': musica,
        'tipo': tipo,
        'precio': precio_max,
    }
    
    context = {
        'bares': bares,
        'eventos': eventos,
        'filtros': filtros,
        'localidades': localidades,
        'tipos_musica': tipos_musica,
    }
    
    return render(request, 'core/reservador/filtros-reservador.html', context)


def soporte_faq(request):
    """
    Vista para la página de Soporte y FAQ
    """
    return render(request, 'core/reservador/soporte_FaQ-reservador.html')
