from django.core.management.base import BaseCommand
from events.models import CategoriaEvento

class Command(BaseCommand):
    help = 'Carga las categorías de eventos más comunes en la base de datos'

    def handle(self, *args, **kwargs):
        categorias = [
            ('Chiva rumbera', 'Evento que inicia en el bar y continúa en una chiva con música y recorrido.'),
            ('Conciertos en vivo', 'Presentaciones musicales con artistas o bandas en directo.'),
            ('DJ sets', 'Presentaciones musicales por DJs con mezclas en vivo.'),
            ('Eventos benéficos', 'Actividades organizadas con propósito solidario o comunitario.'),
            ('Fiesta de comedia + rumba', 'Presentaciones de comedia en vivo con un comediante en escena.'),
            ('Fiesta de Guaracha', 'Noche dedicada a la guaracha con ambientación acorde.'),
            ('Influencers nights', 'Encuentros con creadores de contenido, transmisiones en vivo y dinámicas.'),
            ('Fiesta de lanzamiento', 'Presentación de productos, marcas o campañas con DJs y promociones.'),
            ('Fiesta de maridaje', 'Degustación de bebidas (cervezas, vinos, cócteles) combinadas con platos gourmet.'),
            ('Fiesta de reggaetón old school', 'Noche dedicada a los clásicos del reggaetón con ambientación urbana.'),
            ('Fiesta de salsa y bachata', 'Clases y baile libre con música latina en vivo o DJs especializados.'),
            ('Fiesta de talentos locales', 'Espacio para cantantes, bailarines o artistas emergentes de la zona.'),
            ('Fiesta temática retro', 'Eventos ambientados en décadas como los 70s, 80s o 90s, con música y vestuario.'),
            ('Fiestas de disfraces', 'Eventos temáticos donde los asistentes visten disfraces.'),
            ('Jam sessions', 'Encuentros musicales informales donde los músicos improvisan.'),
            ('Karaoke nights', 'Noches de karaoke para que los asistentes canten sus canciones favoritas.'),
            ('Ladies night', 'Eventos con promociones especiales dirigidos al público femenino.'),
            ('Speed dating', 'Citas rápidas para solteros o encuentros.'),
            ('Stand-up comedy', 'Stand-up comedy seguido de fiesta con DJ o música en vivo.'),
            ('Transmisión de partidos', 'Eventos donde se proyectan partidos de fútbol u otros deportes en vivo.'),
            ('Trivia night', 'Noches de preguntas y respuestas para grupos de amigos o equipos.'),
            ('Otro', '')
        ]

        creadas = 0
        actualizadas = 0

        for nombre, descripcion in categorias:
            obj, created = CategoriaEvento.objects.update_or_create(
                nombre=nombre,
                defaults={'descripcion': descripcion}
            )
            if created:
                creadas += 1
            else:
                actualizadas += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Proceso completado: {creadas} categorías creadas, {actualizadas} actualizadas.'
            )
        )