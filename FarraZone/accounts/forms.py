import os
from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import UserCreationForm
from django.conf import settings
from .models import Usuario, TipoUsuario, Reservador
from bars.models import GestorBar, Ubicacion, Localidad, TipoMusica

#formularios reservador

# Formulario para el registro del usuario reservador
class ReservadorForm(UserCreationForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'apellido', 'username', 'email', 'telefono', 'password1', 'password2']
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'username': 'Nombre de Usuario',
            'email': 'Correo Electrónico',
            'telefono': 'Teléfono'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'password1': forms.PasswordInput(attrs={'class': 'form-control'}),
            'password2': forms.PasswordInput(attrs={'class': 'form-control'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
        return user

# Formulario para el registro de datos del reservador
class ReservadorRegistrationForm(forms.ModelForm):
    class Meta:
        model = Reservador
        fields = ['fecha_nacimiento', 'genero', 'tipo_documento', 'documento']
        labels = {
            'fecha_nacimiento': 'Fecha de Nacimiento',
            'genero': 'Género',
            'tipo_documento': 'Tipo de Documento',
            'documento': 'Número de Documento'
        }
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'genero': forms.Select(attrs={'class': 'form-select'}),
            'tipo_documento': forms.Select(attrs={'class': 'form-select'}),
            'documento': forms.TextInput(attrs={'class': 'form-control'})
        }

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        super().__init__(*args, **kwargs)
        # Verificamos que el usuario esté autenticado
        if not self.request.user.is_authenticated:
            raise forms.ValidationError("Debe estar autenticado para completar este registro")
        self.fields['fecha_nacimiento'].required = True  # Requerido para registro

# Formulario para editar el perfil del usuario de reservador
class UsuarioEditForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'apellido', 'username', 'email', 'telefono']
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'username': 'Nombre de Usuario',
            'email': 'Correo Electrónico',
            'telefono': 'Teléfono'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'username': forms.TextInput(attrs={'class': 'form-control', 'readonly': 'readonly'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'readonly': 'readonly'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].disabled = True
        self.fields['email'].disabled = True

# Formulario para editar el perfil del reservador
class ReservadorEditForm(forms.ModelForm):
    class Meta:
        model = Reservador
        fields = ['genero', 'tipo_documento', 'documento']
        labels = {
            'genero': 'Género',
            'tipo_documento': 'Tipo de Documento',
            'documento': 'Número de Documento'
        }
        widgets = {
            'tipo_documento': forms.Select(attrs={'class': 'form-select'}),
            'documento': forms.TextInput(attrs={'class': 'form-control'}),
            'genero': forms.Select(attrs={'class': 'form-select'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Si es una instancia existente (edición), configuramos los campos como solo lectura
        if self.instance.pk:
            self.fields['tipo_documento'].disabled = True
            self.fields['documento'].disabled = True
            
            # Eliminamos la validación requerida para estos campos en edición
            self.fields['tipo_documento'].required = False
            self.fields['documento'].required = False

    def get_fecha_nacimiento_formateada(self):
        """Devuelve la fecha de nacimiento formateada en español"""
        if self.instance and self.instance.fecha_nacimiento:
            return self.instance.fecha_nacimiento.strftime('%d de %B de %Y')
        return ''


#formularios gestorBar

# Formulario para el registro del usuario gestor de bar
class GestorBarUserForm(UserCreationForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'apellido', 'username', 'email', 'telefono', 'password1', 'password2']
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'username': 'Nombre de Usuario',
            'email': 'Correo Electrónico',
            'telefono': 'Teléfono'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'password1': forms.PasswordInput(attrs={'class': 'form-control'}),
            'password2': forms.PasswordInput(attrs={'class': 'form-control'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
        return user

# Formulario para el registro de datos del gestor de bar
class GestorBarRegistrationForm(forms.ModelForm):
    # Campos extra para la ubicación
    direccion = forms.CharField(max_length=100, label='Dirección')
    localidad = forms.ModelChoiceField(
        queryset=Localidad.objects.all(),
        label='Localidad',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    class Meta:
        model = GestorBar
        fields = [
            'nombre_bar',
            'pagina_web',
            'imagen_bar',
            'valor_cover',
            'descripcion',
            'codigo_vestimenta',
            'horario_bar',
            'NIT',
            'tipo_musica'
        ]
        labels = {
            'nombre_bar': 'Nombre del Bar',
            'pagina_web': 'Página Web',
            'imagen_bar': 'Imagen del Bar',
            'valor_cover': 'Valor de Cover',
            'descripcion': 'Descripción',
            'codigo_vestimenta': 'Código de Vestimenta',
            'horario_bar': 'Horario del Bar',
            'NIT': 'NIT',
            'tipo_musica': 'Tipo de Música'
        }
        widgets = {
            'nombre_bar': forms.TextInput(attrs={'class': 'form-control'}),
            'pagina_web': forms.URLInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'horario_bar': forms.TextInput(attrs={'class': 'form-control'}),
            'NIT': forms.TextInput(attrs={'class': 'form-control'}),
            'valor_cover': forms.NumberInput(attrs={'class': 'form-control'}),
            'imagen_bar': forms.ClearableFileInput(attrs={'class': 'form-control'})
        }

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        super().__init__(*args, **kwargs)
        # Verificamos que el usuario esté autenticado
        if not self.request.user.is_authenticated:
            raise forms.ValidationError("Debe estar autenticado para completar este registro")
        self.fields['tipo_musica'].widget.attrs.update({'class': 'form-select'})
        self.fields['valor_cover'].widget.attrs.update({'min': '0'})
        self.fields['NIT'].widget.attrs.update({'pattern': '[0-9]{10}'})
        
        # Configuramos el select para codigo_vestimenta
        self.fields['codigo_vestimenta'].widget = forms.Select(
            choices=[
                ('', 'Seleccione una opción'),
                ('NO_APLICA', 'No aplica'),
                ('CASUAL', 'Casual'),
                ('SMART_CASUAL', 'Smart Casual'),
                ('FORMAL', 'Formal'),
                ('DEPORTIVO', 'Deportivo')
            ],
            attrs={'class': 'form-select'}
        )
        
    def clean_NIT(self):
        nit = self.cleaned_data.get('NIT')
        if len(nit) != 10:
            raise forms.ValidationError('El NIT debe tener exactamente 10 dígitos')
        
        # Verificar que el NIT no exista ya
        if GestorBar.objects.filter(NIT=nit).exists():
            raise forms.ValidationError('Este NIT ya está registrado')
        
        return nit

    def save(self, commit=True):
        gestorbar = super().save(commit=False)
        if commit:
            gestorbar.save()
            # Creamos la ubicación
            ubicacion = Ubicacion(
                direccion=self.cleaned_data['direccion'],
                localidad=self.cleaned_data['localidad'],
                bar=gestorbar
            )
            ubicacion.save()
        return gestorbar
    
# Formulario para editar el perfil del usuario de gestor de bar
class UsuarioGestorBarForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'apellido', 'username', 'email', 'telefono']
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'username': 'Nombre de Usuario',
            'email': 'Correo Electrónico',
            'telefono': 'Teléfono'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'username': forms.TextInput(attrs={'class': 'form-control', 'readonly': 'readonly'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'readonly': 'readonly'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].disabled = True
        self.fields['email'].disabled = True 
    
# Formulario para editar el perfil del gestor de bar
class GestorBarEditForm(forms.ModelForm):
    # Campos extra para la ubicación
    direccion = forms.CharField(max_length=100)
    localidad = forms.ModelChoiceField(queryset=Localidad.objects.all())
    imagen_bar = forms.ImageField(required=False, widget=forms.ClearableFileInput(attrs={'class': 'form-control'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Configuramos los querysets después de la inicialización
        if 'tipo_musica' in self.fields:
            self.fields['tipo_musica'].label = 'Tipo de Música'
            self.fields['tipo_musica'].queryset = TipoMusica.objects.all()
        if 'localidad' in self.fields:
            self.fields['localidad'].queryset = Localidad.objects.all()
        
        # Agregamos placeholders y clases para mejor UX
        for field in self.fields:
            if field != 'NIT':  # NIT se muestra pero en modo solo lectura
                self.fields[field].widget.attrs.update({'class': 'form-control'})
            if field == 'codigo_vestimenta':
                self.fields[field].widget = forms.Select(
                    choices=[
                        ('', 'Seleccione una opción'),
                        ('NO_APLICA', 'No aplica'),
                        ('CASUAL', 'Casual'),
                        ('SMART_CASUAL', 'Smart Casual'),
                        ('FORMAL', 'Formal'),
                        ('DEPORTIVO', 'Deportivo')
                    ],
                    attrs={'class': 'form-select'}
                )
        
        # Hacemos campos opcionales durante la edición
        if self.instance.pk:  # Si es edición
            self.fields['horario_bar'].required = False
            self.fields['direccion'].required = False
            self.fields['localidad'].required = False
            self.fields['NIT'].required = False  # Hacemos NIT no requerido durante edición
            
            # Modificamos NIT para que sea solo lectura
            self.fields['NIT'].widget.attrs.update({'readonly': 'readonly'})

    class Meta:
        model = GestorBar
        fields = [
            'nombre_bar',
            'pagina_web',
            'imagen_bar',
            'valor_cover',
            'descripcion',
            'codigo_vestimenta',
            'horario_bar',
            'NIT',
            'tipo_musica'
        ]
        labels = {
            'nombre_bar': 'Nombre del Bar',
            'pagina_web': 'Página Web',
            'imagen_bar': 'Imagen del Bar',
            'valor_cover': 'Valor del Cover',
            'descripcion': 'Descripción del Bar',
            'codigo_vestimenta': 'Código de Vestimenta',
            'horario_bar': 'Horario del Bar',
            'NIT': 'NIT',
            'tipo_musica': 'Tipo de Música'
        }
        widgets = {
            'fecha_fundacion': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'tipo_musica': forms.Select(attrs={'class': 'form-select'}),
            'descripcion': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'valor_cover': forms.NumberInput(attrs={'class': 'form-control'})
        }

    def clean_NIT(self):
        NIT = self.cleaned_data.get('NIT')
        if self.instance.pk:  # Si es edición
            # Devolvemos el NIT actual del gestor, no el que viene del formulario
            return self.instance.NIT
        if GestorBar.objects.filter(NIT=NIT).exists():
            raise forms.ValidationError('Este NIT ya está registrado')
        return NIT

    def save(self, commit=True):
        gestorbar = super().save(commit=commit)
        if commit and gestorbar.pk:
            # Actualizar la ubicación existente
            ubicacion = Ubicacion.objects.get(bar=gestorbar)
            ubicacion.direccion = self.cleaned_data.get('direccion')
            ubicacion.localidad = self.cleaned_data.get('localidad')
            ubicacion.save()
        return gestorbar
