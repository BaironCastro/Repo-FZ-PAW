from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth import login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, UpdateView
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.db import transaction
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .forms import ReservadorForm, ReservadorRegistrationForm, UsuarioEditForm, ReservadorEditForm, GestorBarUserForm, GestorBarEditForm, GestorBarRegistrationForm, UsuarioGestorBarForm
from .models import Usuario, TipoUsuario, Reservador
from bars.models import GestorBar, Ubicacion, Localidad, TipoMusica

#controladores de reservador

# Vista para mostrar la página de creación de cuenta del reservador
def creacion_cuenta_reservador(request):
    # Verificar que el usuario está autenticado
    if not request.user.is_authenticated:
        return redirect('accounts:registro_usuario_reservador')
    
    # Crear formulario de usuario con los datos actuales del usuario
    usuario_form = ReservadorForm(instance=request.user)
    
    if request.method == 'POST':
        return redirect('accounts:registro_reservador')
    
    # Verificar que el usuario es reservador
    if not request.user.es_reservador():
        messages.error(request, 'No tienes permiso para acceder a esta página')
        return redirect('accounts:registro_usuario_reservador')
    
    return render(request, 'accounts/reservador/creacion_cuenta_reservador.html', {
        'usuario_form': usuario_form,
        'nombre_completo': f"{request.user.nombre} {request.user.apellido}",
        'user_id': request.user.id
    })

# Vista para registro de usuario reservador
def registro_usuario_reservador(request):
    if request.method == 'POST':
        form = ReservadorForm(request.POST)
        if form.is_valid():
            try:
                user = form.save(commit=False)  # No guardamos aún
                # Establecer el tipo de usuario como reservador
                tipo_usuario_obj, created = TipoUsuario.objects.get_or_create(tipo='RESERVADOR')
                user.tipo_usuario = tipo_usuario_obj
                user.save()  # Ahora guardamos
                login(request, user)
                # Redirigir al registro de datos del reservador
                return redirect('accounts:registro_reservador')
            except Exception as e:
                form.add_error(None, str(e))
    else:
        # Crear el formulario con el tipo de usuario por defecto
        tipo_usuario_obj, created = TipoUsuario.objects.get_or_create(tipo='RESERVADOR')
        initial_data = {
            'tipo_usuario': tipo_usuario_obj
        }
        form = ReservadorForm(initial=initial_data)
    return render(request, 'accounts/reservador/registro_usuario_reservador.html', {'form': form})

# Vista para registro de reservador
class ReservadorFormView(LoginRequiredMixin, CreateView):
    model = Reservador
    form_class = ReservadorRegistrationForm
    template_name = 'accounts/reservador/registro_datosReservador.html'
    
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs
    
    def dispatch(self, request, *args, **kwargs):
        # Verificamos que el usuario esté autenticado y sea reservador
        if not request.user.is_authenticated:
            return redirect('accounts:registro-datos-reservador')
        return super().dispatch(request, *args, **kwargs)
    
    def form_valid(self, form):
        # Asignar el usuario actual al perfil de Reservador
        form.instance.usuario = self.request.user
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('core:reservador_home')

# Vista para editar perfil de reservador
@login_required
def editar_perfil_reservador(request):
    usuario = request.user
    reservador = usuario.reservador
    
    if request.method == 'POST':
        usuario_form = UsuarioEditForm(request.POST, instance=usuario)
        reservador_form = ReservadorEditForm(request.POST, instance=reservador)
        
        if usuario_form.is_valid() and reservador_form.is_valid():
            usuario_form.save()
            reservador_form.save()
            messages.success(request, 'Perfil actualizado exitosamente')
            return redirect('accounts:editar_perfil_reservador')
        else:
            messages.error(request, 'Hubo errores al actualizar el perfil')
    else:
        usuario_form = UsuarioEditForm(instance=usuario)
        reservador_form = ReservadorEditForm(instance=reservador)
    
    return render(request, 'accounts/reservador/editar_reservador.html', {
        'usuario_form': usuario_form,
        'reservador_form': reservador_form
    })

# Vista para cerrar sesión reservador
@login_required
def logout_view_reservador(request):
    """
    Cierra la sesión del usuario reservador y redirige a la página de inicio
    """
    auth_logout(request)
    return redirect('core:homepage_reservador')

# Vista para abandonar el registro reservador
@login_required
def abandonar_registro_reservador(request):
    """
    Elimina el usuario y su perfil si no se completa el registro reservador
    """
    user = request.user
    usuario = user.usuario
    
    # Eliminamos el usuario y su perfil
    usuario.delete()
    user.delete()
    
    # Cerramos la sesión
    logout(request)
    
    return redirect('accounts:registro_usuario_reservador')



#controladores de gestor de bar

# Vista para mostrar la página de creación de cuenta del gestor de bar
def creacion_cuenta_gestorbar(request):
    return render(request, 'accounts/gestor/creacion_cuenta_gestorBar.html', {'user': request.user})

# Vista para registro de usuario gestor de bar
class RegistroUsuarioGestorBarView(CreateView):
    form_class = GestorBarUserForm
    template_name = 'accounts/gestor/registro_usuario_gestorBar.html'
    
    def form_valid(self, form):
        try:
            user = form.save(commit=False)
            # Establecemos el tipo de usuario como gestor de bar
            tipo_usuario_obj, created = TipoUsuario.objects.get_or_create(tipo='GESTOR_BAR')
            user.tipo_usuario = tipo_usuario_obj
            user.save()
            
            # Autenticamos al usuario
            login(self.request, user)
            
            # Redirigimos al formulario de registro de datos del gestor de bar
            return redirect('accounts:registro_gestorbar')
        
        except Exception as e:
            form.add_error(None, str(e))
            return self.form_invalid(form)
    
    def get_success_url(self):
        return reverse_lazy('accounts:registro_gestorbar')

# Vista para registro de gestor de bar
class GestorBarFormView(CreateView):
    form_class = GestorBarRegistrationForm
    template_name = 'accounts/gestor/registro_gestorBar.html'
    success_url = reverse_lazy('core:gestor_home')
    
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('accounts:login_gestorbar')
        return super().dispatch(request, *args, **kwargs)
    
    def form_valid(self, form):
        try:
            # Guardar el GestorBar
            gestor = form.save(commit=False)
            gestor.usuario = self.request.user
            gestor.save()
            
            # Iniciar sesión automáticamente
            login(self.request, self.request.user)
            
            # Crear la Ubicacion asociada
            ubicacion = Ubicacion(
                direccion=form.cleaned_data['direccion'],
                localidad=form.cleaned_data['localidad'],
                bar=gestor
            )
            ubicacion.save()
            
            # Aseguramos que el tipo de usuario esté correcto
            tipo_usuario = TipoUsuario.objects.get(tipo='GESTOR_BAR')
            self.request.user.tipo_usuario = tipo_usuario
            self.request.user.save()
            
            # Redirección explícita
            return redirect('core:gestor_home')
            
        except Exception as e:
            form.add_error(None, str(e))
            return self.form_invalid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['abandonar_registro_url'] = reverse_lazy('accounts:abandonar_registro_gestorbar')
        return context
        
# Vista para editar perfil de gestor de bar
@login_required
def editar_perfil_gestor(request):
    try:
        gestorbar = request.user.gestorbar
        ubicacion = Ubicacion.objects.get(bar=gestorbar)
    except (GestorBar.DoesNotExist, Ubicacion.DoesNotExist):
        return redirect('accounts:registro_gestorbar')

    if request.method == 'POST':
        # Formulario para editar el perfil del gestor
        gestor_form = GestorBarEditForm(request.POST, request.FILES, instance=gestorbar)
        # Formulario para editar el usuario
        user_form = UsuarioGestorBarForm(request.POST, instance=request.user)
        
        if gestor_form.is_valid() and user_form.is_valid():
            try:
                gestorbar = gestor_form.save()
                user_form.save()
                # Actualizar la ubicación
                ubicacion, created = Ubicacion.objects.get_or_create(bar=gestorbar)
                ubicacion.direccion = gestor_form.cleaned_data['direccion']
                ubicacion.save()
                messages.success(request, 'Los cambios se han guardado exitosamente')
                return redirect('accounts:editar_perfil_gestor')
            except Exception as e:
                messages.error(request, f'Error al guardar los cambios: {str(e)}')
                return render(request, 'accounts/gestor/editar_gestorbar.html', {
                    'gestor_form': gestor_form,
                    'user_form': user_form,
                    'ubicacion': ubicacion
                })
        else:
            messages.error(request, 'Hubo un error al guardar los cambios')
            return render(request, 'accounts/gestor/editar_gestorbar.html', {
                'gestor_form': gestor_form,
                'user_form': user_form,
                'ubicacion': ubicacion
            })
    else:
        try:
            gestor_form = GestorBarEditForm(instance=gestorbar, initial={
                'direccion': ubicacion.direccion,
                'localidad': ubicacion.localidad
            })
            user_form = UsuarioGestorBarForm(instance=request.user)
            print("Formulario inicializado con datos:", gestor_form.initial)
        except Exception as e:
            print(f"Error al inicializar el formulario: {str(e)}")
            gestor_form = GestorBarEditForm()
            user_form = UsuarioGestorBarForm()

    return render(request, 'accounts/gestor/editar_gestorbar.html', {
        'gestor_form': gestor_form,
        'user_form': user_form,
        'ubicacion': ubicacion
    })

# Vista para cerrar sesión gestor de bar
@login_required
def logout_view_gestorbar(request):
    """
    Cierra la sesión del gestor de bar y redirige a la página de inicio de gestor
    """
    auth_logout(request)
    return redirect('core:homepage_gestorBar')

# Vista para abandonar el registro gestor de bar
@login_required
def abandonar_registro_gestorbar(request):
    """
    Elimina el usuario y su perfil si no se completa el registro gestor de bar
    """
    user = request.user
    usuario = user.usuario
    
    # Eliminamos el usuario y su perfil
    usuario.delete()
    user.delete()
    
    # Cerramos la sesión
    logout(request)
    
    return redirect('accounts:registro_usuario_gestorBar')




#controladores generales

# Vista personalizada para el login
class CustomLoginView(LoginView):
    
    def get_template_names(self):
        if self.request.resolver_match.url_name == 'login_gestorbar':
            return ['accounts/gestor/login_gestorBar.html']
        return ['accounts/reservador/login_reservador.html']
    
    def get_success_url(self):
        if self.request.user.es_reservador():
            return reverse_lazy('core:reservador_home')
        else:  # GESTOR_BAR
            return reverse_lazy('core:gestor_home')

# Vista para cerrar sesión
@login_required
def logout_view(request):
    auth_logout(request)
    return redirect('core:homepage_reservador')