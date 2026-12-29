"""Lightweight ES/EN translation dictionary for Turismo San Sebastián."""

SUPPORTED_LANGS = ('es', 'en')

STRINGS = {
    'es': {
        'html_lang': 'es-CL',
        'og_locale': 'es_CL',
        'meta_title_home': 'Tours en Puerto Montt | {site_name} – {tagline}',
        'meta_desc_home': (
            'Agencia de turismo en Puerto Montt con más de {years} años de experiencia. '
            'Tours a Chiloé, Volcán Osorno, Saltos del Petrohué, Carretera Austral y Termas de Puyehue.'
        ),
        'nav_home': 'Inicio',
        'nav_destinations': 'Destinos',
        'nav_story': 'Nuestra historia',
        'hero_sub': 'Viajes y excursiones en Puerto Montt y la Región de Los Lagos',
        'search_destination': 'Destino',
        'search_all_destinations': 'Todos los destinos',
        'search_when': '¿Cuándo?',
        'search_people': 'Personas',
        'search_adults': 'Adultos',
        'search_children': 'Niños',
        'search_button': 'Buscar',
        'search_filter': 'Filtrar',
        'search_tour_label': 'Buscar tour',
        'search_tour_placeholder': 'Ej: Chiloé, Petrohué, Volcán...',
        'tours_title': 'Nuestros Tours desde Puerto Montt',
        'tours_subtitle': 'Explora los principales atractivos del sur de Chile junto a guías locales',
        'view_all_destinations': 'Ver todos los destinos →',
        'from_label': 'Desde',
        'view_tour': 'Ver tour',
        'book_now': 'Reservar',
        'story_title': 'Nuestra historia',
        'story_p1': 'Somos una agencia de turismo con {years} años de experiencia y queremos que conozcas cada rincón del Sur.',
        'story_p2': 'Debes venir preparado para cualquier condición de tiempo, lluvia, sol, viento, porque así es nuestra tierra.',
        'story_p3': 'Nuestro equipo está conformado por personas del Sur y que permite tener una visión más concreta de esta parte del mundo.',
        'story_p4': 'Bienvenidos y a disfrutar de todos nuestros tours a partir de ahora.',
        'story_highlight': '¡Viajemos juntos el Sur de Chile!',
        'faq_title': 'Preguntas Frecuentes',
        'faq_subtitle': 'Todo lo que necesitas saber antes de reservar tu tour en Puerto Montt.',
        'faq_cta': '¿Tienes otra duda? Escríbenos →',
        'exp_text': 'Años de experiencia recorriendo los hermosos lugares que tiene nuestra región',
        'all_destinations_title': 'Todos nuestros Destinos y Tours',
        'tours_in_prefix': 'Tours en',
        'no_tours_found': 'No encontramos tours con ese filtro.',
        'see_all_tours': 'Ver todos los tours',
        'breadcrumb_home': 'Inicio',
        'breadcrumb_destinations': 'Destinos',
        'duration_label': 'Duración:',
        'departure_label': 'Salida:',
        'description_heading': 'Descripción del Tour',
        'itinerary_heading': 'Itinerario Referencial',
        'includes_heading': 'Qué incluye',
        'not_includes_heading': 'No incluye',
        'rate_per_person': 'Tarifa por persona desde',
        'adult_fare_label': 'Adulto',
        'child_fare_label': 'Niño',
        'child_free_label': 'Gratis',
        'subtotal_adults': 'Adultos',
        'subtotal_children': 'Niños',
        'estimated_total': 'Total estimado',
        'request_booking': 'Reservar y continuar al pago',
        'submit_booking': 'Continuar al Checkout',
        'checkout_title': 'Finalizar Reserva y Pago',
        'checkout_subtitle': 'Revisa el detalle de tarifas según adultos y niños antes de confirmar.',
        'checkout_method_heading': 'Elige tu método de pago',
        'checkout_flow_title': 'Pago online (Flow / Webpay)',
        'checkout_flow_desc': 'Simulación de pago inmediato con tarjeta de débito o crédito. La reserva queda confirmada al instante.',
        'checkout_transfer_title': 'Transferencia bancaria / Coordinar por WhatsApp',
        'checkout_transfer_desc': 'Reserva tu cupo ahora y coordina el pago directamente con la agencia.',
        'checkout_pay_btn': 'Pagar ahora (Demo)',
        'checkout_transfer_btn': 'Confirmar reserva por transferencia',
        'checkout_summary_title': 'Resumen de tu reserva',
        'checkout_code_label': 'Código',
        'checkout_traveler_label': 'Pasajero',
        'checkout_date_label': 'Fecha',
        'checkout_date_tbd': 'Por definir',
        'checkout_total_label': 'Total a pagar',
        'confirm_paid_title': '¡Pago confirmado!',
        'confirm_paid_desc': 'Tu reserva fue pagada y confirmada correctamente. Te enviaremos los detalles de salida.',
        'confirm_pending_title': '¡Reserva registrada!',
        'confirm_pending_desc': 'Tu cupo quedó pre-reservado. Contáctanos por WhatsApp indicando tu código para finalizar la transferencia.',
        'confirm_ref_label': 'Referencia de pago',
        'confirm_status_label': 'Estado de pago',
        'confirm_status_paid': 'Pagada',
        'confirm_status_unpaid': 'Pendiente de transferencia',
        'confirm_back_tours': 'Ver más tours',
        'confirm_wa_btn': 'Enviar comprobante por WhatsApp',
        'whatsapp_inquiry': 'Consultar por WhatsApp',
        'footer_tagline': 'Viajes y Tours en Puerto Montt y la X Región de Los Lagos',
        'footer_address_label': 'Dirección:',
        'footer_phone_label': 'Teléfono:',
        'footer_email_label': 'Email:',
        'footer_popular_destinations': 'Destinos Populares',
        'footer_info': 'Información',
        'footer_all_tours': 'Todos los Tours',
        'footer_story': 'Nuestra historia',
        'footer_faq': 'Preguntas Frecuentes',
        'footer_rights': 'Todos los derechos reservados.',
        'footer_sub': 'Agencia de turismo receptivo en Puerto Montt, Región de Los Lagos',
        'wa_float_text': '¿Necesitas ayuda? Hablemos!',
        'wa_default_msg': 'Hola Turismo San Sebastián, necesito información sobre sus tours desde Puerto Montt.',
        'wa_tour_msg': 'Hola, quiero reservar el tour',
        'booking_success': '¡Solicitud recibida para "{title}"! Te contactaremos a la brevedad para confirmar disponibilidad.',
        'form_labels': {
            'full_name': 'Nombre completo',
            'email': 'Correo electrónico',
            'phone': 'Teléfono / WhatsApp',
            'travel_date': 'Fecha tentativa',
            'adults': 'Adultos',
            'children': 'Niños',
            'notes': 'Comentarios',
        },
        'lang_label_es': 'Español',
        'lang_label_en': 'English',
    },
    'en': {
        'html_lang': 'en',
        'og_locale': 'en_US',
        'meta_title_home': 'Tours in Puerto Montt | {site_name} – Lake District & Patagonia Excursions',
        'meta_desc_home': (
            'Tour agency in Puerto Montt with over {years} years of experience. '
            'Guided tours to Chiloé Island, Osorno Volcano, Petrohué Waterfalls, Carretera Austral and Puyehue Hot Springs.'
        ),
        'nav_home': 'Home',
        'nav_destinations': 'Destinations',
        'nav_story': 'Our Story',
        'hero_sub': 'Guided tours and excursions in Puerto Montt & Chile’s Lake District',
        'search_destination': 'Destination',
        'search_all_destinations': 'All destinations',
        'search_when': 'When?',
        'search_people': 'Guests',
        'search_adults': 'Adults',
        'search_children': 'Children',
        'search_button': 'Search',
        'search_filter': 'Filter',
        'search_tour_label': 'Search tour',
        'search_tour_placeholder': 'E.g., Chiloé, Petrohué, Volcano...',
        'tours_title': 'Our Tours from Puerto Montt',
        'tours_subtitle': 'Explore the top highlights of southern Chile with experienced local guides',
        'view_all_destinations': 'View all destinations →',
        'from_label': 'From',
        'view_tour': 'View tour',
        'book_now': 'Book now',
        'story_title': 'Our Story',
        'story_p1': 'We are a local tour agency with {years} years of experience, eager to show you every corner of southern Chile.',
        'story_p2': 'Come prepared for any weather — rain, sun, or wind — because that is part of the magic of our land.',
        'story_p3': 'Our team is made up of locals from the south, giving you an authentic perspective on this part of the world.',
        'story_p4': 'Welcome aboard and enjoy all of our guided excursions from today onward.',
        'story_highlight': 'Let’s travel southern Chile together!',
        'faq_title': 'Frequently Asked Questions',
        'faq_subtitle': 'Everything you need to know before booking your tour in Puerto Montt.',
        'faq_cta': 'Have another question? Message us →',
        'exp_text': 'Years of experience exploring the breathtaking landscapes of the Lake District',
        'all_destinations_title': 'All Destinations & Tours',
        'tours_in_prefix': 'Tours in',
        'no_tours_found': 'No tours matched your filter.',
        'see_all_tours': 'View all tours',
        'breadcrumb_home': 'Home',
        'breadcrumb_destinations': 'Destinations',
        'duration_label': 'Duration:',
        'departure_label': 'Departure:',
        'description_heading': 'Tour Overview',
        'itinerary_heading': 'Sample Itinerary',
        'includes_heading': 'Included',
        'not_includes_heading': 'Not Included',
        'rate_per_person': 'Price per person from',
        'adult_fare_label': 'Adult',
        'child_fare_label': 'Child',
        'child_free_label': 'Free',
        'subtotal_adults': 'Adults',
        'subtotal_children': 'Children',
        'estimated_total': 'Estimated total',
        'request_booking': 'Book & Proceed to Payment',
        'submit_booking': 'Continue to Checkout',
        'checkout_title': 'Complete Booking & Payment',
        'checkout_subtitle': 'Review your adult and child fare breakdown before confirming.',
        'checkout_method_heading': 'Choose your payment method',
        'checkout_flow_title': 'Online payment (Flow / Webpay)',
        'checkout_flow_desc': 'Instant demo checkout with debit or credit card. Your booking is confirmed immediately.',
        'checkout_transfer_title': 'Bank transfer / Coordinate on WhatsApp',
        'checkout_transfer_desc': 'Hold your spot now and complete payment directly with the agency.',
        'checkout_pay_btn': 'Pay now (Demo)',
        'checkout_transfer_btn': 'Confirm booking via transfer',
        'checkout_summary_title': 'Booking Summary',
        'checkout_code_label': 'Code',
        'checkout_traveler_label': 'Traveler',
        'checkout_date_label': 'Date',
        'checkout_date_tbd': 'To be confirmed',
        'checkout_total_label': 'Total due',
        'confirm_paid_title': 'Payment confirmed!',
        'confirm_paid_desc': 'Your booking has been paid and confirmed. We will send you departure details shortly.',
        'confirm_pending_title': 'Booking received!',
        'confirm_pending_desc': 'Your spot is held. Message us on WhatsApp with your booking code to complete the transfer.',
        'confirm_ref_label': 'Payment reference',
        'confirm_status_label': 'Payment status',
        'confirm_status_paid': 'Paid',
        'confirm_status_unpaid': 'Awaiting transfer',
        'confirm_back_tours': 'Browse more tours',
        'confirm_wa_btn': 'Send confirmation on WhatsApp',
        'whatsapp_inquiry': 'Ask on WhatsApp',
        'footer_tagline': 'Tours and Excursions in Puerto Montt & Chile’s Lake District',
        'footer_address_label': 'Address:',
        'footer_phone_label': 'Phone:',
        'footer_email_label': 'Email:',
        'footer_popular_destinations': 'Popular Destinations',
        'footer_info': 'Information',
        'footer_all_tours': 'All Tours',
        'footer_story': 'Our Story',
        'footer_faq': 'FAQ',
        'footer_rights': 'All rights reserved.',
        'footer_sub': 'Inbound tour agency in Puerto Montt, Los Lagos Region, Chile',
        'wa_float_text': 'Need help? Chat with us!',
        'wa_default_msg': 'Hi Turismo San Sebastián, I would like information about your tours from Puerto Montt.',
        'wa_tour_msg': 'Hi, I would like to book the tour',
        'booking_success': 'Request received for "{title}"! We will contact you shortly to confirm availability.',
        'form_labels': {
            'full_name': 'Full name',
            'email': 'Email address',
            'phone': 'Phone / WhatsApp',
            'travel_date': 'Preferred date',
            'adults': 'Adults',
            'children': 'Children',
            'notes': 'Notes / Comments',
        },
        'lang_label_es': 'Español',
        'lang_label_en': 'English',
    },
}

FAQS_BY_LANG = {
    'es': [
        {
            'question': '¿Cuáles son los mejores tours desde Puerto Montt?',
            'answer': (
                'Entre los tours más solicitados desde Puerto Montt destacan la excursión a Chiloé Full Day, '
                'Volcán Osorno y Saltos del Petrohué, Puerto Varas y Frutillar, Carretera Austral y Termas de Puyehue.'
            ),
        },
        {
            'question': '¿Desde dónde salen las excursiones de Turismo San Sebastián?',
            'answer': (
                'La mayoría de nuestros tours salen desde el Terminal de Buses de Puerto Montt '
                '(Av. Diego Portales 1001, Local 7), con opción de coordinar punto de encuentro en el centro.'
            ),
        },
        {
            'question': '¿Cómo puedo reservar un tour en Puerto Montt?',
            'answer': (
                'Puedes solicitar tu reserva directamente en la ficha de cada tour completando el formulario '
                'con la fecha y cantidad de pasajeros, o escribirnos por WhatsApp para confirmar disponibilidad inmediata.'
            ),
        },
        {
            'question': '¿Qué suelen incluir los tours y excursiones?',
            'answer': (
                'Por lo general incluyen transporte turístico autorizado, guía local en español y seguro de pasajeros. '
                'El almuerzo y las entradas a parques nacionales o museos no suelen estar incluidos, salvo indicación expresa.'
            ),
        },
        {
            'question': '¿Los tours se realizan si llueve en Puerto Montt?',
            'answer': (
                'Sí. En la Región de Los Lagos el clima es cambiante y nuestras salidas operan con normalidad '
                'salvo alertas climáticas o cierres de ruta. Recomendamos ropa impermeable y calzado cómodo.'
            ),
        },
    ],
    'en': [
        {
            'question': 'What are the best tours from Puerto Montt?',
            'answer': (
                'Our most popular excursions from Puerto Montt include the Chiloé Island Full Day tour, '
                'Osorno Volcano and Petrohué Waterfalls, Puerto Varas & Frutillar, Carretera Austral, and Puyehue Hot Springs.'
            ),
        },
        {
            'question': 'Where do Turismo San Sebastián tours depart from?',
            'answer': (
                'Most excursions depart from the Puerto Montt Bus Terminal '
                '(Av. Diego Portales 1001, Local 7), with optional downtown pickup coordination.'
            ),
        },
        {
            'question': 'How can I book a tour in Puerto Montt?',
            'answer': (
                'You can request a booking directly on each tour page by filling out the form with your preferred date '
                'and number of guests, or message us on WhatsApp for fast availability confirmation.'
            ),
        },
        {
            'question': 'What is typically included in the tours?',
            'answer': (
                'Tours generally include licensed tourist transportation, a local guide, and passenger insurance. '
                'Lunch and national park or museum entrance fees are usually excluded unless stated otherwise.'
            ),
        },
        {
            'question': 'Do tours operate if it rains in Puerto Montt?',
            'answer': (
                'Yes. Weather in the Lake District changes quickly and our departures run normally unless there are '
                'severe weather alerts or road closures. We recommend waterproof clothing and comfortable shoes.'
            ),
        },
    ],
}

DESTINATION_EN = {
    'volcan-osorno-petrohue': {'name': 'Osorno Volcano – Petrohué'},
    'chiloe': {'name': 'Chiloé Island'},
    'carretera-austral-hornopiren': {'name': 'Carretera Austral Hornopirén'},
    'petrohue': {'name': 'Petrohué'},
    'puyehue': {'name': 'Puyehue'},
    'tagua-tagua': {'name': 'Tagua Tagua'},
}

TOUR_EN = {
    'volcan-osorno-petrohue': {
        'title': 'Osorno Volcano – Petrohué',
        'duration': 'Full Day (09:00 - 18:30)',
        'departure_point': 'Puerto Montt Bus Terminal',
        'short_description': 'Visit Puerto Varas, the Petrohué River Waterfalls, Todos los Santos Lake, and the slopes of Osorno Volcano.',
        'description': (
            'Discover the most iconic highlights of Chile’s Lake District in a single full-day tour from Puerto Montt. '
            'Travel along Lake Llanquihue passing through Puerto Varas, admire the turquoise cascades at the Petrohué '
            'Waterfalls (Vicente Pérez Rosales National Park), enjoy views of Todos los Santos Lake, and ascend the '
            'slopes of the majestic Osorno Volcano.'
        ),
        'includes': ['Licensed tourist transportation', 'Local guide (Spanish)', 'Passenger insurance'],
        'not_includes': ['Lunch', 'National park entrance fee', 'Optional lake navigation or chairlift'],
    },
    'chiloe': {
        'title': 'Chiloé Island Full Day',
        'duration': 'Full Day (08:30 - 19:30)',
        'departure_point': 'Puerto Montt Bus Terminal',
        'short_description': 'Ferry across the Chacao Channel, Ancud, Castro, stilt houses (palafitos), and UNESCO heritage churches of Chiloé.',
        'description': (
            'Cross the Chacao Channel by ferry to explore the mystical Big Island of Chiloé. Discover its living '
            'traditions, wooden heritage churches, local artisan markets, colorful stilt houses (palafitos) in Castro, '
            'and the coastal charm of Ancud alongside local southern guides.'
        ),
        'includes': ['Licensed tourist transportation', 'Local guide (Spanish)', 'Passenger insurance'],
        'not_includes': ['Lunch', 'Museum entrance fees'],
    },
    'carretera-austral-hornopiren': {
        'title': 'Carretera Austral Hornopirén',
        'duration': 'Full Day (08:30 - 19:00)',
        'departure_point': 'Puerto Montt Bus Terminal',
        'short_description': 'Explore the start of the Carretera Austral, Caleta La Arena, ferry crossing, and the fjord town of Hornopirén.',
        'description': (
            'Head south along the dramatic opening stretch of the legendary Carretera Austral (Southern Highway). '
            'Pass through Caleta La Arena, cross the Reloncaví Estuary by ferry, and discover the lush temperate '
            'rainforest, fjords, and volcanic landscapes surrounding Hornopirén.'
        ),
        'includes': ['Licensed tourist transportation', 'Local guide (Spanish)', 'Passenger insurance'],
        'not_includes': ['Lunch', 'Entrance fees or optional activities'],
    },
    'petrohue': {
        'title': 'Petrohué Waterfalls',
        'duration': 'Half Day / Full Day',
        'departure_point': 'Puerto Montt Bus Terminal',
        'short_description': 'Direct excursion to the Petrohué River Waterfalls with optional navigation on Todos los Santos Lake.',
        'description': (
            'Enjoy a scenic excursion focused on the volcanic rock formations and emerald rapids of the Petrohué '
            'Waterfalls inside Vicente Pérez Rosales National Park, with free time for photos and optional boat '
            'navigation across Todos los Santos Lake.'
        ),
        'includes': ['Licensed tourist transportation', 'Local guide (Spanish)', 'Passenger insurance'],
        'not_includes': ['Lunch', 'National park entrance fee', 'Optional boat navigation'],
    },
    'termas-de-puyehue': {
        'title': 'Puyehue Hot Springs',
        'duration': 'Full Day (08:30 - 19:00)',
        'departure_point': 'Puerto Montt Bus Terminal',
        'short_description': 'Relaxing day in natural thermal pools surrounded by Valdivian rainforest in Puyehue National Park.',
        'description': (
            'Unwind in mineral-rich thermal waters nestled inside the lush Valdivian rainforest of Puyehue National '
            'Park. A comfortable full-day escape from Puerto Montt combining scenic lake views with relaxation.'
        ),
        'includes': ['Licensed tourist transportation', 'Local guide (Spanish)', 'Passenger insurance'],
        'not_includes': ['Lunch', 'Hot springs entrance ticket'],
    },
    'tagua-tagua': {
        'title': 'Tagua Tagua Park',
        'duration': 'Full Day',
        'departure_point': 'Puerto Montt Bus Terminal',
        'short_description': 'Adventure into Tagua Tagua Park, the Puelo Valley, and the tranquil lake of the same name.',
        'description': (
            'Explore one of the hidden natural gems of the Los Lagos Region. Journey into the Puelo Valley and '
            'Tagua Tagua Lake, surrounded by ancient forests, granite walls, waterfalls, and pristine Patagonian nature.'
        ),
        'includes': ['Licensed tourist transportation', 'Local guide (Spanish)', 'Passenger insurance'],
        'not_includes': ['Lunch', 'Park entrance and ferry fees'],
    },
    'parque-nacional-chiloe-cucao': {
        'title': 'Chiloé National Park, Cucao',
        'duration': 'Full Day',
        'departure_point': 'Puerto Montt Bus Terminal',
        'short_description': 'Coastal trails, wild Pacific Ocean beaches, and untouched nature in Cucao, Chiloé Island.',
        'description': (
            'Visit the western coast of Chiloé Island where dense temperate rainforest meets the open Pacific Ocean. '
            'Walk accessible interpretive trails in Chiloé National Park and experience the tranquil shores of Cucao.'
        ),
        'includes': ['Licensed tourist transportation', 'Local guide (Spanish)', 'Passenger insurance'],
        'not_includes': ['Lunch', 'National park entrance fee'],
    },
    'muelle-de-la-luz-chepu': {
        'title': 'Muelle de la Luz, Chepu',
        'duration': 'Full Day',
        'departure_point': 'Puerto Montt Bus Terminal',
        'short_description': 'Visit the iconic Muelle de la Luz viewpoint on the coastal sector of Chepu in northern Chiloé.',
        'description': (
            'Discover the dramatic coastal cliffs and photogenic wooden pier known as Muelle de la Luz in Chepu, '
            'northern Chiloé. Ideal for nature lovers and photographers seeking an off-the-beaten-path experience.'
        ),
        'includes': ['Licensed tourist transportation', 'Local guide (Spanish)', 'Passenger insurance'],
        'not_includes': ['Lunch', 'Site entrance fees'],
    },
}


def get_lang(request):
    q = request.GET.get('lang')
    if q in SUPPORTED_LANGS:
        return q
    session_lang = request.session.get('lang') if hasattr(request, 'session') else None
    if session_lang in SUPPORTED_LANGS:
        return session_lang
    cookie_lang = request.COOKIES.get('site_lang')
    if cookie_lang in SUPPORTED_LANGS:
        return cookie_lang
    return 'es'


def get_strings(lang, site_settings=None):
    base = dict(STRINGS.get(lang, STRINGS['es']))
    years = site_settings.years_experience if site_settings else 20
    site_name = site_settings.site_name if site_settings else 'Turismo San Sebastián'
    tagline = site_settings.tagline if site_settings else base['footer_tagline']
    base['meta_title_home'] = base['meta_title_home'].format(site_name=site_name, tagline=tagline)
    base['meta_desc_home'] = base['meta_desc_home'].format(years=years)
    base['story_p1'] = base['story_p1'].format(years=years)
    return base


def get_faqs(lang):
    return FAQS_BY_LANG.get(lang, FAQS_BY_LANG['es'])


def translate_tour(tour, lang):
    if lang != 'en' or not tour:
        return None
    return TOUR_EN.get(tour.slug)


def translate_dest(dest, lang):
    if lang != 'en' or not dest:
        return None
    return DESTINATION_EN.get(dest.slug)
