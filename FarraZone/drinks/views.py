from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import TipoBebida, Marca, BebidaBar
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from decimal import Decimal
from django.db.models import Q
from django.core.paginator import Paginator


# vistas de catalogo bebidas
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import TipoBebida, Marca, BebidaBar
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages


@login_required
def gestion_catalogo_bebidas(request):
    """
    Vista para gestionar el catálogo de tipos de bebida y marcas
    """
    tipos = TipoBebida.objects.all()
    marcas = Marca.objects.all()
    return render(request, 'drinks/gestion_catalogo.html', {
        'tipos': tipos,
        'marcas': marcas
    })


@login_required
def listar_tipos_bebida(request):
    """
    Lista todos los tipos de bebida
    """
    tipos = TipoBebida.objects.all()
    return render(request, 'drinks/listar_tipos.html', {'tipos': tipos})


@login_required
def crear_tipo_bebida(request):
    """
    Crea un nuevo tipo de bebida
    """
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        if nombre:
            TipoBebida.objects.create(nombre=nombre)
            messages.success(request, 'Tipo de bebida creado exitosamente')
            return redirect('drinks:listar_tipos')
    return render(request, 'drinks/crear_tipo.html')


@login_required
def editar_tipo_bebida(request, pk):
    """
    Edita un tipo de bebida existente
    """
    tipo = get_object_or_404(TipoBebida, pk=pk)
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        if nombre:
            tipo.nombre = nombre
            tipo.save()
            messages.success(
                request, 'Tipo de bebida actualizado exitosamente')
            return redirect('drinks:listar_tipos')
    return render(request, 'drinks/editar_tipo.html', {'tipo': tipo})


@login_required
def eliminar_tipo_bebida(request, pk):
    """
    Elimina un tipo de bebida
    """
    tipo = get_object_or_404(TipoBebida, pk=pk)
    if request.method == 'POST':
        tipo.delete()
        messages.success(request, 'Tipo de bebida eliminado exitosamente')
        return redirect('drinks:listar_tipos')
    return render(request, 'drinks/eliminar_tipo.html', {'tipo': tipo})


@login_required
def listar_marcas(request):
    """
    Lista todas las marcas
    """
    marcas = Marca.objects.all()
    return render(request, 'drinks/listar_marcas.html', {'marcas': marcas})


@login_required
def crear_marca(request):
    """
    Crea una nueva marca
    """
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        tipo_bebida_id = request.POST.get('tipo_bebida')
        if nombre and tipo_bebida_id:
            tipo_bebida = get_object_or_404(TipoBebida, pk=tipo_bebida_id)
            Marca.objects.create(nombre=nombre, tipo_bebida=tipo_bebida)
            messages.success(request, 'Marca creada exitosamente')
            return redirect('drinks:listar_marcas')
    return render(request, 'drinks/crear_marca.html')


@login_required
def editar_marca(request, pk):
    """
    Edita una marca existente
    """
    marca = get_object_or_404(Marca, pk=pk)
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        tipo_bebida_id = request.POST.get('tipo_bebida')
        if nombre and tipo_bebida_id:
            marca.nombre = nombre
            marca.tipo_bebida = get_object_or_404(
                TipoBebida, pk=tipo_bebida_id)
            marca.save()
            messages.success(request, 'Marca actualizada exitosamente')
            return redirect('drinks:listar_marcas')
    return render(request, 'drinks/editar_marca.html', {'marca': marca})


@login_required
def eliminar_marca(request, pk):
    """
    Elimina una marca
    """
    marca = get_object_or_404(Marca, pk=pk)
    if request.method == 'POST':
        marca.delete()
        messages.success(request, 'Marca eliminada exitosamente')
        return redirect('drinks:listar_marcas')
    return render(request, 'drinks/eliminar_marca.html', {'marca': marca})


@login_required
def gestion_bebidas(request):
    """
    Vista para gestionar las bebidas específicas del bar
    """
    gestor = request.user.gestorbar
    bebidas = BebidaBar.objects.filter(
        bar=gestor).select_related('marca__tipo_bebida')
    tipos_bebida = TipoBebida.objects.all()

    # Aplicar filtros
    search_query = request.GET.get('search', '')
    tipo_id = request.GET.get('tipo')
    precio_min = request.GET.get('precio_min')
    precio_max = request.GET.get('precio_max')
    disponibilidad = request.GET.get('disponibilidad')

    if search_query:
        bebidas = bebidas.filter(
            Q(marca__nombre__icontains=search_query) |
            Q(descripcion__icontains=search_query)
        )

    if tipo_id:
        bebidas = bebidas.filter(marca__tipo_bebida_id=tipo_id)

    if precio_min:
        bebidas = bebidas.filter(precio__gte=float(precio_min))

    if precio_max:
        bebidas = bebidas.filter(precio__lte=float(precio_max))
        
    if disponibilidad in ['0', '1']:
        bebidas = bebidas.filter(disponibilidad=bool(int(disponibilidad)))

    # Paginación
    paginator = Paginator(bebidas, 10)  # 10 bebidas por página
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'drinks/bebida_list.html', {
        'bebidas': page_obj,
        'tipos_bebida': tipos_bebida,
        'page_obj': page_obj,
        'is_paginated': page_obj.has_other_pages(),
    })


@login_required
def crear_bebida_bar(request):
    """
    Crea una nueva bebida para el bar
    """
    # Print model fields for debugging
    print("\n=== Marca Model Fields ===")
    for field in Marca._meta.fields:
        print(f"- {field.name} ({field.get_internal_type()})")
    print("=========================\n")

    gestor = request.user.gestorbar

    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            marca_id = request.POST.get('marca')
            mililitros = request.POST.get('mililitros')
            cantidad_botella = request.POST.get('cantidad_botella')
            precio = request.POST.get('precio')
            descripcion = request.POST.get('descripcion', '').strip()

            # Validar campos requeridos
            if not all([marca_id, mililitros, precio]):
                messages.error(
                    request, 'Por favor complete todos los campos requeridos')
                raise ValueError('Faltan campos requeridos')

            # Convertir y validar tipos de datos
            try:
                mililitros_int = int(mililitros)
                cantidad_botella_int = int(
                    cantidad_botella) if cantidad_botella else 1
                precio_decimal = Decimal(precio)

                if precio_decimal <= 0:
                    messages.error(request, 'El precio debe ser mayor a cero')
                    raise ValueError('Precio inválido')

            except (ValueError, InvalidOperation) as e:
                messages.error(
                    request, 'Error en los datos proporcionados. Verifique los valores ingresados.')
                raise

            # Obtener la marca
            try:
                marca = Marca.objects.get(pk=marca_id)
                print("Marca encontrada:", marca)
            except Marca.DoesNotExist:
                messages.error(request, 'La marca seleccionada no es válida')
                raise

            # Crear la bebida
            bebida = BebidaBar(
                bar=gestor,
                marca=marca,
                mililitros=mililitros_int,
                cantidad_botella=cantidad_botella_int,
                precio=precio_decimal,
                descripcion=descripcion,
                disponibilidad=True  # Siempre True por defecto
            )

            # Manejar la carga de la imagen
            if 'imagen' in request.FILES:
                bebida.imagen = request.FILES['imagen']

            # Guardar la bebida
            bebida.save()
            messages.success(request, '¡Bebida creada exitosamente!')
            return redirect('drinks:gestion_bebidas')

        except Exception as e:
            # Si hay un error, se mostrará el mensaje de error ya configurado
            # y se recargará el formulario con los datos ingresados
            pass

    # Para GET o si hay un error en el formulario
    tipos_bebida = TipoBebida.objects.all()

    # Solo cargar marcas si ya se seleccionó un tipo de bebida
    tipo_bebida_id = request.POST.get('tipo_bebida')
    if tipo_bebida_id:
        marcas = Marca.objects.filter(
            tipo_bebida_id=tipo_bebida_id, activo=True)
    else:
        marcas = Marca.objects.none()

    # Mantener los datos del formulario en caso de error
    form_data = {
        'tipo_bebida_id': tipo_bebida_id or '',
        'marca_id': request.POST.get('marca', ''),
        'mililitros': request.POST.get('mililitros', ''),
        'cantidad_botella': request.POST.get('cantidad_botella', '1'),
        'precio': request.POST.get('precio', ''),
        'descripcion': request.POST.get('descripcion', '')
    }

    return render(request, 'drinks/crear-bebida.html', {
        'tipos_bebida': tipos_bebida,
        'marcas': marcas,
        'form_data': form_data
    })


@login_required
def toggle_disponibilidad(request, pk):
    """
    Cambia el estado de disponibilidad de una bebida
    """
    if request.method == 'POST':
        try:
            bebida = BebidaBar.objects.get(pk=pk, bar=request.user.gestorbar)
            bebida.disponibilidad = not bebida.disponibilidad
            bebida.save()
            messages.success(
                request, f'Disponibilidad actualizada correctamente a {"Disponible" if bebida.disponibilidad else "Agotado"}')
        except BebidaBar.DoesNotExist:
            messages.error(request, 'Bebida no encontrada')

    return redirect('drinks:gestion_bebidas')


@login_required
def editar_bebida_bar(request, pk):
    """
    Edita una bebida existente del bar
    """
    print(f"\n=== Iniciando edición de bebida ID: {pk} ===")
    bebida = get_object_or_404(BebidaBar, pk=pk)
    print(f"Bebida encontrada: {bebida}")
    print(
        f"Bar de la bebida: {bebida.bar}, Usuario actual: {request.user.gestorbar}")

    if bebida.bar != request.user.gestorbar:
        print("Error: El usuario no tiene permisos para editar esta bebida")
        return redirect('drinks:gestion_bebidas')

    if request.method == 'POST':
        print("\n=== Datos del formulario recibidos ===")
        print(f"POST data: {request.POST}")
        print(f"FILES data: {request.FILES}")

        marca_id = request.POST.get('marca')
        mililitros = request.POST.get('mililitros')
        cantidad_botella = request.POST.get('cantidad_botella')
        precio = request.POST.get('precio')
        descripcion = request.POST.get('descripcion')
        disponibilidad = request.POST.get('disponibilidad') == 'on'

        print(
            f"Datos recibidos - Marca: {marca_id}, Mililitros: {mililitros}, Precio: {precio}, Disponibilidad: {disponibilidad}")

        if not all([marca_id, mililitros, precio]):
            messages.error(
                request, 'Por favor complete todos los campos requeridos')
            print("Error: Faltan campos requeridos")
            print(
                f"marca_id: {marca_id}, mililitros: {mililitros}, precio: {precio}")
        else:
            try:
                # Validar que los campos numéricos sean válidos
                try:
                    mililitros_int = int(mililitros)
                    cantidad_botella_int = int(
                        cantidad_botella) if cantidad_botella else 1
                    precio_decimal = Decimal(precio)
                except (ValueError, InvalidOperation) as e:
                    messages.error(request, 'Error en los datos numéricos')
                    print(f"Error en datos numéricos: {e}")
                    raise

                # Verificar que la marca existe
                try:
                    marca = get_object_or_404(Marca, pk=marca_id)
                except Http404:
                    messages.error(request, 'La marca seleccionada no existe')
                    print(f"Error: La marca con ID {marca_id} no existe")
                    raise

                # Actualizar los campos
                bebida.marca = marca
                bebida.mililitros = mililitros_int
                bebida.cantidad_botella = cantidad_botella_int
                bebida.precio = precio_decimal
                bebida.descripcion = descripcion or ''
                bebida.disponibilidad = disponibilidad
                print("Campos actualizados correctamente")

                # Depuración: Mostrar información sobre los archivos recibidos
                print("Archivos recibidos:", request.FILES)
                print("¿Contiene 'imagen'?", 'imagen' in request.FILES)

                # Manejar la carga de la nueva imagen
                if 'imagen' in request.FILES and request.FILES['imagen']:
                    print("Nueva imagen recibida:",
                          request.FILES['imagen'].name)
                    # Eliminar la imagen anterior si existe
                    if bebida.imagen:
                        try:
                            print("Eliminando imagen anterior:",
                                  bebida.imagen.path)
                            bebida.imagen.delete(save=False)
                        except Exception as e:
                            print(f"Error al eliminar imagen anterior: {e}")
                    bebida.imagen = request.FILES['imagen']
                    print("Nueva imagen asignada")
                # Manejar el caso de eliminar la imagen
                elif 'eliminar_imagen' in request.POST and request.POST.get('eliminar_imagen') == 'on':
                    print("Eliminando imagen por checkbox")
                    if bebida.imagen:
                        try:
                            print("Eliminando imagen actual:",
                                  bebida.imagen.path)
                            bebida.imagen.delete(save=False)
                        except Exception as e:
                            print(f"Error al eliminar imagen: {e}")
                    bebida.imagen = None

                try:
                    try:
                        bebida.save()
                        print("Bebida guardada exitosamente")
                        print(
                            f"Datos guardados: Marca: {bebida.marca}, Mililitros: {bebida.mililitros}, Precio: {bebida.precio}, Imagen: {bebida.imagen}")
                        messages.success(
                            request, 'Bebida actualizada exitosamente')
                        return redirect('drinks:gestion_bebidas')
                    except Exception as e:
                        print(f"Error al guardar la bebida: {str(e)}")
                        messages.error(
                            request, f'Error al guardar los cambios: {str(e)}')
                        # No hacemos return aquí para que el código continúe y muestre el formulario con los errores
                except Exception as e:
                    print(f"Error al guardar la bebida: {str(e)}")
                    messages.error(
                        request, f'Error al guardar los cambios: {str(e)}')

            except Exception as e:
                messages.error(
                    request, f'Error al actualizar la bebida: {str(e)}') 
    marcas = Marca.objects.all()
    return render(request, 'drinks/editar_bebida.html', {
        'bebida': bebida,
        'marcas': marcas
    })


@login_required
def eliminar_bebida_bar(request, pk):
    """
    Elimina una bebida del bar y su imagen asociada
    """
    bebida = get_object_or_404(BebidaBar, pk=pk)
    if bebida.bar != request.user.gestorbar:
        return redirect('drinks:gestion_bebidas')

    if request.method == 'POST':
        try:
            # Eliminar la imagen si existe
            if bebida.imagen:
                bebida.imagen.delete(save=False)
            bebida.delete()
            messages.success(request, 'Bebida eliminada exitosamente')
        except Exception as e:
            messages.error(request, f'Error al eliminar la bebida: {str(e)}')

        return redirect('drinks:gestion_bebidas')

    return render(request, 'drinks/eliminar_bebida.html', {'bebida': bebida})


@login_required
def obtener_marcas_por_tipo(request, tipo_id):
    """
    Vista que devuelve las marcas para un tipo de bebida específico
    """
    try:
        marcas = Marca.objects.filter(
            tipo_bebida_id=tipo_id
        ).values('id', 'nombre')
        return JsonResponse({'marcas': list(marcas)}, safe=False)
    except Exception as e:
        print(f"Error en obtener_marcas_por_tipo: {str(e)}")
        return JsonResponse({'error': 'Error al obtener las marcas'}, status=400)
