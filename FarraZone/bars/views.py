from django.shortcuts import render
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import TipoMusica, Localidad, Ubicacion, GestorBar
from django.contrib.auth.decorators import login_required
from drinks.models import Marca, BebidaBar
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages

# Vistas para TipoMusica
class TipoMusicaListView(ListView):
    model = TipoMusica
    template_name = 'bars/tipo_musica_list.html'
    context_object_name = 'tipo_musica_list'

class TipoMusicaCreateView(CreateView):
    model = TipoMusica
    template_name = 'bars/tipo_musica_form.html'
    fields = ['tipo']
    success_url = reverse_lazy('bars:tipo_musica_list')

class TipoMusicaDetailView(DetailView):
    model = TipoMusica
    template_name = 'bars/tipo_musica_detail.html'
    context_object_name = 'tipo_musica'

class TipoMusicaUpdateView(UpdateView):
    model = TipoMusica
    template_name = 'bars/tipo_musica_form.html'
    fields = ['tipo']
    success_url = reverse_lazy('bars:tipo_musica_list')

class TipoMusicaDeleteView(DeleteView):
    model = TipoMusica
    template_name = 'bars/tipo_musica_confirm_delete.html'
    success_url = reverse_lazy('bars:tipo_musica_list')


# Vistas para Localidad
class LocalidadListView(ListView):
    model = Localidad
    template_name = 'bars/localidad_list.html'
    context_object_name = 'localidad_list'

class LocalidadCreateView(CreateView):
    model = Localidad
    template_name = 'bars/localidad_form.html'
    fields = ['ciudad', 'localidad']
    success_url = reverse_lazy('bars:localidad_list')

class LocalidadDetailView(DetailView):
    model = Localidad
    template_name = 'bars/localidad_detail.html'
    context_object_name = 'localidad'

class LocalidadUpdateView(UpdateView):
    model = Localidad
    template_name = 'bars/localidad_form.html'
    fields = ['ciudad', 'localidad']
    success_url = reverse_lazy('bars:localidad_list')

class LocalidadDeleteView(DeleteView):
    model = Localidad
    template_name = 'bars/localidad_confirm_delete.html'
    success_url = reverse_lazy('bars:localidad_list')

# Vistas para Ubicacion
class UbicacionListView(ListView):
    model = Ubicacion
    template_name = 'bars/ubicacion_list.html'
    context_object_name = 'ubicacion_list'

class UbicacionCreateView(CreateView):
    model = Ubicacion
    template_name = 'bars/ubicacion_form.html'
    fields = ['direccion', 'localidad']
    success_url = reverse_lazy('bars:ubicacion_list')

class UbicacionDetailView(DetailView):
    model = Ubicacion
    template_name = 'bars/ubicacion_detail.html'
    context_object_name = 'ubicacion'

class UbicacionUpdateView(UpdateView):
    model = Ubicacion
    template_name = 'bars/ubicacion_form.html'
    fields = ['direccion', 'localidad']
    success_url = reverse_lazy('bars:ubicacion_list')

class UbicacionDeleteView(DeleteView):
    model = Ubicacion
    template_name = 'bars/ubicacion_confirm_delete.html'
    success_url = reverse_lazy('bars:ubicacion_list')

# Vistas para GestorBar
class GestorBarListView(ListView):
    model = GestorBar
    template_name = 'bars/gestor_bar_list.html'
    context_object_name = 'gestor_bar_list'

class GestorBarCreateView(CreateView):
    model = GestorBar
    template_name = 'bars/gestor_bar_form.html'
    fields = ['usuario', 'nombre_bar', 'horario_bar', 'saldo', 'tipo_musica']
    success_url = reverse_lazy('bars:gestor_bar_list')

class GestorBarDetailView(DetailView):
    model = GestorBar
    template_name = 'bars/gestor_bar_detail.html'
    context_object_name = 'gestor_bar'

class GestorBarUpdateView(UpdateView):
    model = GestorBar
    template_name = 'bars/gestor_bar_form.html'
    fields = ['usuario', 'nombre_bar', 'horario_bar', 'saldo', 'tipo_musica']
    success_url = reverse_lazy('bars:gestor_bar_list')

class GestorBarDeleteView(DeleteView):
    model = GestorBar
    template_name = 'bars/gestor_bar_confirm_delete.html'
    success_url = reverse_lazy('bars:gestor_bar_list')

class DetalleBarView(DetailView):
    """
    Vista para mostrar los detalles de un bar
    """
    model = GestorBar
    template_name = 'bars/detalle_bar.html'
    context_object_name = 'bar'

@login_required
def gestion_bebidas(request):
    """
    Vista para gestionar las bebidas específicas del bar
    """
    gestor = request.user.gestorbar
    bebidas = BebidaBar.objects.filter(bar=gestor)
    return render(request, 'bars/gestion_bebidas.html', {
        'bebidas': bebidas,
        'gestor': gestor
    })

@login_required
def crear_bebida_bar(request):
    """
    Vista para crear una nueva bebida para el bar
    """
    if request.method == 'POST':
        # Aquí iría el código para procesar el formulario
        pass
    return render(request, 'bars/crear_bebida_bar.html')

@login_required
def editar_bebida_bar(request, pk):
    """
    Vista para editar una bebida existente
    """
    bebida = get_object_or_404(BebidaBar, pk=pk)
    if bebida.bar != request.user.gestorbar:
        return redirect('bars:gestion_bebidas')
    
    if request.method == 'POST':
        # Aquí iría el código para procesar el formulario
        pass
    return render(request, 'bars/editar_bebida_bar.html', {'bebida': bebida})

@login_required
def eliminar_bebida_bar(request, pk):
    """
    Vista para eliminar una bebida
    """
    bebida = get_object_or_404(BebidaBar, pk=pk)
    if bebida.bar != request.user.gestorbar:
        return redirect('bars:gestion_bebidas')
    
    if request.method == 'POST':
        bebida.delete()
        messages.success(request, 'Bebida eliminada correctamente')
        return redirect('bars:gestion_bebidas')
    
    return render(request, 'bars/eliminar_bebida_confirm.html', {'bebida': bebida})