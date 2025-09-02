from django.core.management.base import BaseCommand
from bars.models import TipoMusica

class Command(BaseCommand):
    help = 'Crea los tipos de música por defecto'

    def handle(self, *args, **options):
        # Mapeamos los nombres visibles a las claves del modelo
        tipos = {
            'Bachata': 'BACHATA',
            'Crossover': 'CROSSOVER',
            'Cumbia & Música Tropical': 'CUMBIA & MUSICA TROPICAL',
            'Dance hall & Reggae': 'DANCE HALL & REGGAE',
            'Electrónica & House': 'ELECTRONICA & HOUSE',
            'Hip-Hop & Rap & R&B': 'HIP-HOP & RAP & R&B',
            'Jazz & Blues': 'JAZZ & BLUES',
            'Música Clásica & Instrumental': 'MUSICA CLASICA & INSTRUMENTAL',
            'Pop & Comercial': 'POP & COMERCIAL',
            'Popular & Norteña Rave': 'POPULAR & NORTEÑA RAVE',
            'Reggaetón & Urbano': 'REGGAETON & URBANO',
            'Rock & Metal & Punk': 'ROCK & METAL & PUNK',
            'Salsa & Merengue': 'SALSA',
            'Vallenato': 'VALLENATO',
            'Otro': 'OTRO'
        }

        # Creamos los tipos de música usando las claves correctas
        for tipo, clave in tipos.items():
            TipoMusica.objects.get_or_create(tipo=tipo)
            self.stdout.write(self.style.SUCCESS(f'Tipo de música creado: {tipo} ({clave})'))

        for tipo in tipos:
            TipoMusica.objects.get_or_create(tipo=tipo)
            self.stdout.write(self.style.SUCCESS(f'Tipo de música creado: {tipo}'))
