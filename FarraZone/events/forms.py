from django import forms
from .models import Evento

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ['nombre', 'descripcion', 'fecha_inicio', 'fecha_fin', 
                 'capacidad', 'precio_entrada', 'categoria', 'imagen_evento']
        widgets = {
            'fecha_inicio': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }, format='%Y-%m-%dT%H:%M'),
            'fecha_fin': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }, format='%Y-%m-%dT%H:%M'),
            'descripcion': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        # Si se pasa include_estado=True, añadir el campo estado
        include_estado = kwargs.pop('include_estado', False)
        super().__init__(*args, **kwargs)
        
        if include_estado:
            self.fields['estado'] = forms.ChoiceField(
                choices=Evento.ESTADOS,
                required=True,
                widget=forms.Select(attrs={'class': 'form-select'})
            )
        
        # Hacer que la imagen no sea obligatoria
        self.fields['imagen_evento'].required = False