from django.core.management.base import BaseCommand
from bars.models import TipoBebida

class Command(BaseCommand):
    help = 'Crea los tipos de bebidas'

    def handle(self, *args, **options):
        tipos_bebida = [
            ('Absenta', 'Licor de alta graduación con sabor anisado y hierbas.'),
            ('Aguardiente', 'Bebida típica colombiana, elaborada con caña de azúcar y anís.'),
            ('Brandy', 'Destilado de vino envejecido en barricas de roble.'),
            ('Ginebra', 'Licor aromático con enebro, base de cócteles como el Gin Tonic.'),
            ('Mezcal', 'Destilado mexicano con sabor ahumado, derivado del agave.'),
            ('Pisco', 'Licor peruano y chileno, base del Pisco Sour.'),
            ('Ron', 'Bebida destilada de la caña de azúcar, con variedades doradas y añejadas.'),
            ('Sidra', 'Bebida fermentada de manzana, con versiones espumosas y naturales.'),
            ('Tequila', 'Licor mexicano a base de agave, famoso por su consumo en shots.'),
            ('Vermut', 'Vino macerado con hierbas y especias, ideal para aperitivos.'),
            ('Viche', 'Bebida artesanal del Pacífico colombiano con fuerte sabor a caña.'),
            ('Caipirinha', 'Cóctel brasileño con cachaça, limón y azúcar.'),
            ('Daiquiri', 'Mezcla de ron, limón y azúcar, con versiones frutales.'),
            ('Manhattan', 'Elegante combinación de whisky, vermut y amargo.'),
            ('Margarita', 'Clásico cóctel con tequila, limón y licor de naranja.'),
            ('Mojito', 'Refrescante combinación de ron, hierbabuena, azúcar y limón.'),
            ('Negroni', 'Equilibrio entre ginebra, vermut rojo y Campari.'),
            ('Piña Colada', 'Mezcla tropical de ron, crema de coco y jugo de piña.'),
            ('Cubetazo Aguila', 'Una de las cervezas más populares de Colombia.'),
            ('Cubetazo Andina', 'Cerveza ligera con sabor refrescante.'),
            ('Cubetazo BBC', 'Cerveza artesanal colombiana con varias opciones.'),
            ('Cubetazo Budweiser', 'Cerveza estadounidense de sabor suave.'),
            ('Cubetazo Club Colombia', 'Cerveza premium con diferentes variedades.'),
            ('Cubetazo Corona', 'Cerveza mexicana ideal para disfrutar fría.'),
            ('Cubetazo Costeñita', 'Cerveza colombiana con un toque costeño.'),
            ('Cubetazo Heineken', 'Cerveza lager con sabor equilibrado.'),
            ('Cubetazo Michelob Ultra', 'Opción ligera y menos calórica.'),
            ('Cubetazo Miller', 'Cerveza americana con sabor suave.'),
            ('Cubetazo Poker', 'Cerveza colombiana muy popular entre jóvenes.'),
            ('Cubetazo Smirnoff', 'Variante de bebidas listas para tomar con vodka.'),
            ('Cubetazo Stella Artois', 'Cerveza belga de mayor calidad y cuerpo.'),
        ]

        for nombre, descripcion in tipos_bebida:
            TipoBebida.objects.get_or_create(nombre=nombre, defaults={'descripcion': descripcion})

        self.stdout.write(self.style.SUCCESS('Tipos de bebida creados exitosamente'))
