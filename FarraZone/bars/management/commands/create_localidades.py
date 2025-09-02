from django.core.management.base import BaseCommand
from bars.models import Localidad

class Command(BaseCommand):
    help = 'Crea las localidades de Bogotá'

    def handle(self, *args, **options):
        localidades = [
            ('Bogotá', 'Antonio Nariño'),
            ('Bogotá', 'Barrios Unidos'),
            ('Bogotá', 'Bosa'),
            ('Bogotá', 'Chapinero'),
            ('Bogotá', 'Ciudad Bolívar'),
            ('Bogotá', 'Engativá'),
            ('Bogotá', 'Fontibón'),
            ('Bogotá', 'Kennedy'),
            ('Bogotá', 'La Candelaria'),
            ('Bogotá', 'Los Mártires'),
            ('Bogotá', 'Puente Aranda'),
            ('Bogotá', 'Rafael Uribe Uribe'),
            ('Bogotá', 'San Cristóbal'),
            ('Bogotá', 'Santa Fe'),
            ('Bogotá', 'Soacha'),
            ('Bogotá', 'Suba'),
            ('Bogotá', 'Sumapaz'),
            ('Bogotá', 'Teusaquillo'),
            ('Bogotá', 'Tunjuelito'),
            ('Bogotá', 'Usaquén'),
            ('Bogotá', 'Usme'),
        ]

        for ciudad, localidad in localidades:
            Localidad.objects.get_or_create(ciudad=ciudad, localidad=localidad)

        self.stdout.write(self.style.SUCCESS('Localidades creadas exitosamente'))
