from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from .emails import send_booking_emails
from .forms import BookingInquiryForm
from .i18n import SUPPORTED_LANGS, get_faqs, get_lang, get_strings, translate_tour
from .models import BookingInquiry, Destination, SiteSettings, Tour

DEFAULT_FAQS = get_faqs('es')


def set_language_view(request, lang_code):
    """Switch active language (es/en) via session + cookie and redirect back safely."""
    lang = lang_code if lang_code in SUPPORTED_LANGS else 'es'
    request.session['lang'] = lang

    next_url = request.GET.get('next') or request.META.get('HTTP_REFERER') or '/'
    if not url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        next_url = '/'

    response = redirect(next_url)
    response.set_cookie('site_lang', lang, max_age=60 * 60 * 24 * 365, samesite='Lax')
    return response


def _get_site_settings():
    return SiteSettings.objects.first() or SiteSettings()


def _absolute_image_url(request, image_url):
    if not image_url:
        return ''
    if image_url.startswith(('http://', 'https://')):
        return image_url
    return request.build_absolute_uri(image_url)


def home(request):
    lang = get_lang(request)
    featured_tours = Tour.objects.filter(is_active=True, is_featured=True).select_related('destination')[:8]
    destinations = Destination.objects.filter(is_active=True)
    return render(
        request,
        'tours/home.html',
        {
            'featured_tours': featured_tours,
            'destinations': destinations,
            'faqs': get_faqs(lang),
        },
    )


def tour_list(request):
    tours = Tour.objects.filter(is_active=True).select_related('destination')
    destinations = Destination.objects.filter(is_active=True)

    dest_slug = request.GET.get('destino', '').strip()
    query = request.GET.get('q', '').strip()
    travel_date = request.GET.get('fecha', '').strip()
    adults = request.GET.get('adultos', '1')
    children = request.GET.get('ninos', '0')

    selected_destination = None
    if dest_slug:
        selected_destination = Destination.objects.filter(slug=dest_slug, is_active=True).first()
        if selected_destination:
            tours = tours.filter(destination=selected_destination)

    if query:
        tours = tours.filter(
            Q(title__icontains=query)
            | Q(short_description__icontains=query)
            | Q(description__icontains=query)
            | Q(destination__name__icontains=query)
        )

    return render(
        request,
        'tours/tour_list.html',
        {
            'tours': tours,
            'destinations': destinations,
            'selected_destination': selected_destination,
            'dest_slug': dest_slug,
            'query': query,
            'travel_date': travel_date,
            'adults': adults,
            'children': children,
        },
    )


def destination_detail(request, slug):
    selected_destination = get_object_or_404(Destination, slug=slug, is_active=True)
    tours = Tour.objects.filter(is_active=True, destination=selected_destination).select_related('destination')
    destinations = Destination.objects.filter(is_active=True)

    return render(
        request,
        'tours/tour_list.html',
        {
            'tours': tours,
            'destinations': destinations,
            'selected_destination': selected_destination,
            'dest_slug': selected_destination.slug,
            'query': '',
            'travel_date': request.GET.get('fecha', '').strip(),
            'adults': request.GET.get('adultos', '1'),
            'children': request.GET.get('ninos', '0'),
        },
    )


def tour_detail(request, slug):
    tour = get_object_or_404(Tour.objects.select_related('destination'), slug=slug, is_active=True)
    related_tours = Tour.objects.filter(is_active=True).exclude(pk=tour.pk)[:3]
    lang = get_lang(request)
    strings = get_strings(lang, _get_site_settings())
    tour_tr = translate_tour(tour, lang)
    display_title = tour_tr['title'] if tour_tr else tour.title

    initial = {
        'adults': request.GET.get('adultos', 1),
        'children': request.GET.get('ninos', 0),
        'travel_date': request.GET.get('fecha') or None,
    }

    if request.method == 'POST':
        form = BookingInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.tour = tour
            inquiry.unit_adult_price = tour.price_from
            inquiry.unit_child_price = tour.get_child_price()
            inquiry.total_amount = tour.calculate_total(inquiry.adults, inquiry.children)
            inquiry.save()
            return redirect('tours:checkout', booking_code=inquiry.booking_code)
    else:
        form = BookingInquiryForm(initial=initial)

    # Translate form labels when active language is English
    for field_name, label_text in strings['form_labels'].items():
        if field_name in form.fields:
            form.fields[field_name].label = label_text

    return render(
        request,
        'tours/tour_detail.html',
        {
            'tour': tour,
            'related_tours': related_tours,
            'form': form,
        },
    )


def checkout(request, booking_code):
    booking = get_object_or_404(
        BookingInquiry.objects.select_related('tour', 'tour__destination'),
        booking_code=booking_code,
    )
    if booking.payment_status == 'paid':
        return redirect('tours:checkout_confirmation', booking_code=booking.booking_code)

    if request.method == 'POST':
        method = request.POST.get('payment_method', 'flow')
        if method == 'flow':
            booking.payment_method = 'flow'
            booking.payment_status = 'paid'
            booking.status = 'confirmed'
            booking.payment_ref = f'FLOW-DEMO-{booking.booking_code}'
            booking.paid_at = timezone.now()
            booking.save(update_fields=['payment_method', 'payment_status', 'status', 'payment_ref', 'paid_at'])
        else:
            booking.payment_method = 'transfer'
            booking.save(update_fields=['payment_method'])
        send_booking_emails(booking, request=request, lang=get_lang(request))
        return redirect('tours:checkout_confirmation', booking_code=booking.booking_code)

    return render(request, 'tours/checkout.html', {'booking': booking})


def checkout_confirmation(request, booking_code):
    booking = get_object_or_404(
        BookingInquiry.objects.select_related('tour', 'tour__destination'),
        booking_code=booking_code,
    )
    return render(request, 'tours/checkout_confirmation.html', {'booking': booking})


def robots_txt(request):
    sitemap_url = request.build_absolute_uri('/sitemap.xml')
    llms_url = request.build_absolute_uri('/llms.txt')
    lines = [
        'User-agent: *',
        'Allow: /',
        'Disallow: /admin/',
        'Disallow: /panel/',
        '',
        '# Motores de búsqueda y agentes de IA',
        'User-agent: Googlebot',
        'Allow: /',
        'User-agent: Google-Extended',
        'Allow: /',
        'User-agent: Bingbot',
        'Allow: /',
        'User-agent: OAI-SearchBot',
        'Allow: /',
        'User-agent: GPTBot',
        'Allow: /',
        'User-agent: ChatGPT-User',
        'Allow: /',
        'User-agent: PerplexityBot',
        'Allow: /',
        'User-agent: ClaudeBot',
        'Allow: /',
        'User-agent: anthropic-ai',
        'Allow: /',
        'User-agent: Applebot-Extended',
        'Allow: /',
        '',
        f'Sitemap: {sitemap_url}',
        f'# Guía estructurada para agentes de IA: {llms_url}',
    ]
    return HttpResponse('\n'.join(lines) + '\n', content_type='text/plain; charset=utf-8')


def llms_txt(request):
    """Archivo llms.txt para descubrimiento e indexación por agentes de IA."""
    s = _get_site_settings()
    destinations = Destination.objects.filter(is_active=True)
    tours = Tour.objects.filter(is_active=True).select_related('destination')

    lines = [
        f'# {s.site_name}',
        '',
        f'> {s.meta_description}',
        '',
        f'{s.site_name} es una agencia de turismo receptivo ubicada en {s.address}, Puerto Montt, Región de Los Lagos, Chile, con más de {s.years_experience} años de experiencia operando excursiones guiadas desde Puerto Montt.',
        '',
        '## Contacto y Ubicación',
        f'- Sitio web: {request.build_absolute_uri("/")}',
        f'- Dirección: {s.address}, Puerto Montt, Los Lagos, Chile',
        f'- Teléfono: {s.phone}',
        f'- WhatsApp: https://wa.me/{s.whatsapp_number}',
        f'- Email: {s.email}',
    ]
    if s.instagram_url:
        lines.append(f'- Instagram: {s.instagram_url}')
    lines.extend([
        '',
        '## Destinos',
    ])
    for d in destinations:
        d_url = request.build_absolute_uri(d.get_absolute_url())
        summary = f': {d.summary}' if d.summary else ''
        lines.append(f'- [{d.name}]({d_url}){summary}')

    lines.extend(['', '## Tours y Excursiones desde Puerto Montt'])
    for t in tours:
        t_url = request.build_absolute_uri(t.get_absolute_url())
        dest_label = f' ({t.destination.name})' if t.destination else ''
        lines.append(
            f'- [{t.title}]({t_url}){dest_label} — Desde {t.formatted_price()} CLP | Duración: {t.duration} | Salida: {t.departure_point}. {t.short_description}'
        )

    lines.extend([
        '',
        '## Recursos para Agentes de IA',
        f'- [Documentación completa (llms-full.txt)]({request.build_absolute_uri("/llms-full.txt")})',
        f'- [Catálogo JSON público]({request.build_absolute_uri("/api/tours.json")})',
        f'- [Sitemap XML]({request.build_absolute_uri("/sitemap.xml")})',
    ])
    return HttpResponse('\n'.join(lines) + '\n', content_type='text/plain; charset=utf-8')


def llms_full_txt(request):
    """Base de conocimiento completa en Markdown para agentes de IA y RAG."""
    s = _get_site_settings()
    destinations = Destination.objects.filter(is_active=True)
    tours = Tour.objects.filter(is_active=True).select_related('destination')

    lines = [
        f'# {s.site_name} — Guía Completa de Tours en Puerto Montt',
        '',
        f'> {s.meta_description}',
        '',
        '## Datos de la Agencia',
        f'- **Nombre:** {s.site_name}',
        f'- **Eslogan:** {s.tagline}',
        f'- **Experiencia:** Más de {s.years_experience} años operando en la Región de Los Lagos, Chile.',
        f'- **Dirección:** {s.address}, Puerto Montt, Región de Los Lagos, Chile',
        f'- **Teléfono:** {s.phone}',
        f'- **WhatsApp:** https://wa.me/{s.whatsapp_number}',
        f'- **Correo:** {s.email}',
        f'- **Sitio web:** {request.build_absolute_uri("/")}',
    ]
    if s.instagram_url:
        lines.append(f'- **Instagram:** {s.instagram_url}')
    lines.extend([
        '',
        '## Destinos Cubiertos',
    ])
    for d in destinations:
        lines.append(f'### {d.name}')
        lines.append(f'- URL: {request.build_absolute_uri(d.get_absolute_url())}')
        if d.summary:
            lines.append(f'- Resumen: {d.summary}')
        lines.append('')

    lines.append('## Catálogo Detallado de Tours')
    lines.append('')
    for t in tours:
        lines.extend([
            f'### {t.title}',
            f'- **URL:** {request.build_absolute_uri(t.get_absolute_url())}',
            f'- **Destino:** {t.destination.name if t.destination else "Región de Los Lagos"}',
            f'- **Precio desde:** {t.formatted_price()} CLP por persona',
            f'- **Duración:** {t.duration}',
            f'- **Punto de salida:** {t.departure_point}',
            f'- **Resumen:** {t.short_description}',
            '',
            t.description.strip(),
            '',
        ])
        if t.itinerary:
            lines.extend(['**Itinerario referencial:**', t.itinerary.strip(), ''])
        inc = t.includes_list()
        if inc:
            lines.append('**Qué incluye:**')
            lines.extend(f'- {item}' for item in inc)
            lines.append('')
        not_inc = t.not_includes_list()
        if not_inc:
            lines.append('**No incluye:**')
            lines.extend(f'- {item}' for item in not_inc)
            lines.append('')

    lines.append('## Preguntas Frecuentes')
    lines.append('')
    for faq in DEFAULT_FAQS:
        lines.extend([f'### {faq["question"]}', faq['answer'], ''])

    return HttpResponse('\n'.join(lines) + '\n', content_type='text/plain; charset=utf-8')


def tours_json(request):
    """Catálogo público estructurado en JSON para agentes de IA e integraciones."""
    s = _get_site_settings()
    destinations = Destination.objects.filter(is_active=True)
    tours = Tour.objects.filter(is_active=True).select_related('destination')

    payload = {
        'agency': {
            'name': s.site_name,
            'tagline': s.tagline,
            'description': s.meta_description,
            'url': request.build_absolute_uri('/'),
            'phone': s.phone,
            'whatsapp': f'https://wa.me/{s.whatsapp_number}',
            'email': s.email,
            'instagram': s.instagram_url,
            'address': s.address,
            'city': 'Puerto Montt',
            'region': 'Los Lagos',
            'country': 'CL',
            'years_experience': s.years_experience,
            'geo': {'latitude': -41.4718, 'longitude': -72.9369},
        },
        'destinations': [
            {
                'name': d.name,
                'slug': d.slug,
                'summary': d.summary,
                'url': request.build_absolute_uri(d.get_absolute_url()),
            }
            for d in destinations
        ],
        'tours': [
            {
                'title': t.title,
                'slug': t.slug,
                'destination': t.destination.name if t.destination else None,
                'price_from_clp': t.price_from,
                'currency': 'CLP',
                'duration': t.duration,
                'departure_point': t.departure_point,
                'short_description': t.short_description,
                'description': t.description,
                'includes': t.includes_list(),
                'not_includes': t.not_includes_list(),
                'itinerary': t.itinerary,
                'image_url': _absolute_image_url(request, t.get_image_url()),
                'url': request.build_absolute_uri(t.get_absolute_url()),
                'updated_at': t.updated_at.isoformat(),
            }
            for t in tours
        ],
        'faqs': DEFAULT_FAQS,
    }
    return JsonResponse(payload, json_dumps_params={'ensure_ascii': False, 'indent': 2})
