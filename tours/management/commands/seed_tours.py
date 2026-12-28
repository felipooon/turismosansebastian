from django.core.management.base import BaseCommand
from tours.models import Destination, SiteSettings, Tour


class Command(BaseCommand):
    help = 'Carga datos iniciales de Turismo San Sebastián (destinos y tours reales)'

    def handle(self, *args, **options):
        SiteSettings.objects.get_or_create(pk=1)

        destinations_data = [
            ('volcan-osorno-petrohue', 'Volcán Osorno – Petrohué', 1),
            ('chiloe', 'Chiloé', 2),
            ('carretera-austral-hornopiren', 'Carretera Austral Hornopirén', 3),
            ('petrohue', 'Petrohué', 4),
            ('puyehue', 'Puyehue', 5),
            ('tagua-tagua', 'Tagua Tagua', 6),
        ]
        dest_map = {}
        for slug, name, order in destinations_data:
            dest, _ = Destination.objects.update_or_create(
                slug=slug,
                defaults={
                    'name': name,
                    'order': order,
                    'seo_title': f'Tours a {name} desde Puerto Montt | Turismo San Sebastián',
                    'seo_description': f'Excursiones guiadas a {name} saliendo desde Puerto Montt. Reserva directo con Turismo San Sebastián.',
                },
            )
            dest_map[slug] = dest

        tours_data = [
            {
                'slug': 'volcan-osorno-petrohue',
                'title': 'Volcán Osorno – Petrohué',
                'destination': 'volcan-osorno-petrohue',
                'price_from': 30000,
                'duration': 'Full Day (09:00 - 18:30)',
                'short_description': 'Recorre Puerto Varas, los Saltos del Río Petrohué, Lago Todos los Santos y las faldas del Volcán Osorno.',
                'description': (
                    'Disfruta de uno de los circuitos más emblemáticos de la Región de Los Lagos saliendo desde Puerto Montt. '
                    'Bordeamos el Lago Llanquihue pasando por Puerto Varas hasta llegar al Parque Nacional Vicente Pérez Rosales, '
                    'visitando los Saltos del Petrohué, Lago Todos los Santos y ascendiendo al Centro de Ski del Volcán Osorno.'
                ),
                'itinerary': '09:00 Salida desde Terminal de Buses Puerto Montt\n10:00 Parada panorámica en Puerto Varas\n11:30 Visita Saltos del Petrohué y Lago Todos los Santos\n14:30 Ascenso Volcán Osorno\n18:30 Regreso a Puerto Montt',
                'image_url': 'https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/petrohueprincipal-1-680x500.jpg',
                'order': 1,
            },
            {
                'slug': 'chiloe',
                'title': 'Chiloé',
                'destination': 'chiloe',
                'price_from': 30000,
                'duration': 'Full Day (08:30 - 19:30)',
                'short_description': 'Cruce por Canal de Chacao, Ancud, Castro, palafitos e iglesias patrimoniales de la Isla Grande de Chiloé.',
                'description': (
                    'Vive la magia de la Isla Grande de Chiloé en un tour completo desde Puerto Montt. '
                    'Cruzamos el Canal de Chacao en transbordador, visitamos el Fuerte San Antonio y mercado de Ancud, '
                    'la Iglesia San Francisco de Castro (Patrimonio de la Humanidad), los tradicionales palafitos y la feria artesanal de Dalcahue.'
                ),
                'itinerary': '08:30 Salida desde Puerto Montt\n09:45 Cruce en transbordador Canal de Chacao\n10:45 Visita Ancud y Fuerte San Antonio\n13:30 Castro, Palafitos e Iglesia San Francisco\n16:30 Dalcahue\n19:30 Regreso a Puerto Montt',
                'image_url': 'https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/chiloe-1-680x500.jpg',
                'order': 2,
            },
            {
                'slug': 'carretera-austral-hornopiren',
                'title': 'Carretera Austral Hornopirén',
                'destination': 'carretera-austral-hornopiren',
                'price_from': 30000,
                'duration': 'Full Day (08:30 - 19:00)',
                'short_description': 'Explora el inicio de la Carretera Austral, Caleta La Arena, cruce en barcaza y Hornopirén.',
                'description': (
                    'Adéntrate en la Patagonia Verde recorriendo la Ruta 7 desde Puerto Montt. '
                    'Pasamos por Caleta La Arena, navegamos el Estuario de Reloncaví hasta Caleta Puelche y continuamos '
                    'entre bosques templados lluviosos y fiordos hasta Hornopirén.'
                ),
                'itinerary': '08:30 Salida desde Puerto Montt\n09:30 Caleta La Arena y navegación\n12:00 Llegada a Hornopirén\n18:30 Regreso a Puerto Montt',
                'image_url': 'https://www.turismosansebastian.cl/web/wp-content/uploads/2020/11/hornopiren-plaza-680x500.jpg',
                'order': 3,
            },
            {
                'slug': 'petrohue',
                'title': 'Petrohué',
                'destination': 'petrohue',
                'price_from': 25000,
                'duration': 'Medio Día / Full Day',
                'short_description': 'Excursión directa a los Saltos del Río Petrohué y navegación opcional en el Lago Todos los Santos.',
                'description': (
                    'Ideal para quienes desean conectarse con la naturaleza del Parque Nacional Vicente Pérez Rosales, '
                    'disfrutar las aguas turquesas de los Saltos del Petrohué y admirar los volcanes Osorno y Puntiagudo.'
                ),
                'image_url': 'https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/foto-principal-1-680x500.jpg',
                'order': 4,
            },
            {
                'slug': 'termas-de-puyehue',
                'title': 'Termas de Puyehue',
                'destination': 'puyehue',
                'price_from': 30000,
                'duration': 'Full Day (08:30 - 19:00)',
                'short_description': 'Día de relajo en aguas termales rodeadas de selva valdiviana en el Parque Nacional Puyehue.',
                'description': (
                    'Escápate a las Termas de Puyehue saliendo desde Puerto Montt. Un viaje cómodo hacia el norte de la región '
                    'para disfrutar de piscinas termales y paisajes cordilleranos únicos.'
                ),
                'image_url': 'https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/termas-680x500.jpg',
                'order': 5,
            },
            {
                'slug': 'tagua-tagua',
                'title': 'Tagua Tagua',
                'destination': 'tagua-tagua',
                'price_from': 30000,
                'duration': 'Full Day',
                'short_description': 'Aventura hacia el Parque Tagua Tagua, Valle del Puelo y lago homónimo.',
                'description': (
                    'Descubre uno de los rincones más prístinos de la zona de Cochamó y Puelo, rodeado de paredes graníticas, '
                    'cascadas y bosques milenarios de alerce.'
                ),
                'image_url': 'https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/8-5-680x500.jpg',
                'order': 6,
            },
            {
                'slug': 'parque-nacional-chiloe-cucao',
                'title': 'Parque Nacional Chiloé, Cucao',
                'destination': 'chiloe',
                'price_from': 50000,
                'duration': 'Full Day',
                'short_description': 'Senderos costeros, Pacífico abierto y naturaleza indómita en Cucao, Chiloé.',
                'description': (
                    'Recorrido especial por la costa oeste de la Isla Grande de Chiloé, visitando el Parque Nacional Chiloé '
                    'y sus pasarelas entre tepuales y dunas frente al Océano Pacífico.'
                ),
                'image_url': 'https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/cucao-680x500.jpg',
                'order': 7,
            },
            {
                'slug': 'muelle-de-la-luz-chepu',
                'title': 'Muelle de la luz, Chepu',
                'destination': 'chiloe',
                'price_from': 50000,
                'duration': 'Full Day',
                'short_description': 'Visita al icónico Muelle de la Luz en el sector costero de Chepu, norte de Chiloé.',
                'description': (
                    'Excursión fotográfica y de naturaleza hacia Chepu y el famoso Muelle de la Luz, '
                    'combinando paisajes rurales chilotes y miradores al océano.'
                ),
                'image_url': 'https://www.turismosansebastian.cl/web/wp-content/uploads/2020/10/ancud-680x500.jpg',
                'order': 8,
            },
        ]

        for t in tours_data:
            dest = dest_map.get(t.pop('destination'))
            Tour.objects.update_or_create(
                slug=t['slug'],
                defaults={
                    **t,
                    'destination': dest,
                    'seo_title': f"{t['title']} desde Puerto Montt | Turismo San Sebastián",
                    'seo_description': t['short_description'],
                },
            )

        self.stdout.write(self.style.SUCCESS('Datos de Turismo San Sebastián cargados correctamente.'))
