"""Transactional emails for Turismo San Sebastián (customer boarding pass & agency alert)."""

import logging
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from .i18n import get_strings, translate_tour
from .models import SiteSettings

logger = logging.getLogger(__name__)


def build_email_context(booking, request=None, lang='es'):
    site_settings = SiteSettings.objects.first() or SiteSettings()
    strings = get_strings(lang, site_settings)
    tour_tr = translate_tour(booking.tour, lang) if booking.tour else None
    tour_title = (
        (booking.tour.title_en.strip() if lang == 'en' and booking.tour and booking.tour.title_en.strip() else '')
        or (tour_tr['title'] if tour_tr and tour_tr.get('title') else '')
        or (booking.tour.title if booking.tour else 'Consulta general')
    )
    tour_duration = (
        (booking.tour.duration_en.strip() if lang == 'en' and booking.tour and booking.tour.duration_en.strip() else '')
        or (tour_tr['duration'] if tour_tr and tour_tr.get('duration') else '')
        or (booking.tour.duration if booking.tour else '')
    )
    departure_point = (
        (booking.tour.departure_point_en.strip() if lang == 'en' and booking.tour and booking.tour.departure_point_en.strip() else '')
        or (tour_tr['departure_point'] if tour_tr and tour_tr.get('departure_point') else '')
        or (booking.tour.departure_point if booking.tour else site_settings.address)
    )
    panel_url = request.build_absolute_uri('/panel/') if request else ''
    return {
        'booking': booking,
        'site_settings': site_settings,
        't': strings,
        'is_en': lang == 'en',
        'tour_title': tour_title,
        'tour_duration': tour_duration,
        'departure_point': departure_point,
        'panel_url': panel_url,
    }


def send_booking_emails(booking, request=None, lang='es'):
    """Send customer boarding-pass confirmation and internal agency scheduling email.

    Returns a tuple (customer_sent, agency_sent). Errors are logged without breaking checkout.
    """
    ctx = build_email_context(booking, request=request, lang=lang)
    site_settings = ctx['site_settings']
    from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', None) or site_settings.email
    customer_sent = False
    agency_sent = False

    # 1. Customer boarding pass email (respects ES/EN)
    if booking.email:
        try:
            if lang == 'en':
                subject = f'Boarding Pass {booking.booking_code} – {ctx["tour_title"]} | {site_settings.site_name}'
            else:
                subject = f'Tarjeta de Embarque {booking.booking_code} – {ctx["tour_title"]} | {site_settings.site_name}'

            text_body = render_to_string('emails/boarding_pass.txt', ctx)
            html_body = render_to_string('emails/boarding_pass.html', ctx)

            msg = EmailMultiAlternatives(
                subject=subject,
                body=text_body,
                from_email=from_email,
                to=[booking.email],
                reply_to=[site_settings.email] if site_settings.email else None,
            )
            msg.attach_alternative(html_body, 'text/html')
            msg.send(fail_silently=False)
            customer_sent = True
        except Exception:
            logger.exception('Failed to send boarding pass email for booking %s', booking.booking_code)

    # 2. Internal agency notification email (always in Spanish)
    if site_settings.email:
        try:
            agency_ctx = build_email_context(booking, request=request, lang='es')
            status_tag = 'PAGADA' if booking.payment_status == 'paid' else 'PENDIENTE TRANSFERENCIA'
            subject = f'[Agenda · {status_tag}] {booking.booking_code} – {booking.full_name} ({agency_ctx["tour_title"]})'

            text_body = render_to_string('emails/agency_notification.txt', agency_ctx)
            html_body = render_to_string('emails/agency_notification.html', agency_ctx)

            msg = EmailMultiAlternatives(
                subject=subject,
                body=text_body,
                from_email=from_email,
                to=[site_settings.email],
                reply_to=[booking.email] if booking.email else None,
            )
            msg.attach_alternative(html_body, 'text/html')
            msg.send(fail_silently=False)
            agency_sent = True
        except Exception:
            logger.exception('Failed to send agency email for booking %s', booking.booking_code)

    return customer_sent, agency_sent
