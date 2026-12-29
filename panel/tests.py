from datetime import date
from unittest.mock import MagicMock, patch
import json
import os
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from tours.models import BookingInquiry, Destination, SiteSettings, Tour

User = get_user_model()


class PanelTests(TestCase):
    def setUp(self):
        SiteSettings.objects.create(site_name='Turismo San Sebastián')
        self.staff = User.objects.create_user('staff', 'staff@test.cl', 'pass1234', is_staff=True)
        self.tour = Tour.objects.create(
            title='Tour Prueba',
            slug='tour-prueba',
            price_from=30000,
            short_description='Corto',
            description='Largo',
        )
        self.booking = BookingInquiry.objects.create(
            tour=self.tour,
            full_name='María López',
            email='maria@test.cl',
            phone='+56912345678',
            travel_date=date(2026, 12, 28),
            adults=2,
        )

    def test_panel_requires_login(self):
        res = self.client.get(reverse('panel:dashboard'))
        self.assertEqual(res.status_code, 302)
        self.assertIn('/panel/login/', res['Location'])

    def test_login_and_dashboard_agenda(self):
        res = self.client.post(
            reverse('panel:login'),
            {'username': 'staff', 'password': 'pass1234'},
        )
        self.assertEqual(res.status_code, 302)

        dash = self.client.get(reverse('panel:dashboard'))
        self.assertEqual(dash.status_code, 200)
        self.assertContains(dash, 'María López')
        self.assertContains(dash, 'Agenda y Reservas')

        upd = self.client.post(
            reverse('panel:booking_status', kwargs={'pk': self.booking.pk}),
            {'status': 'confirmed'},
        )
        self.assertEqual(upd.status_code, 302)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.status, 'confirmed')

    def test_panel_tours_view(self):
        self.client.force_login(self.staff)
        res = self.client.get(reverse('panel:tours'))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Tour Prueba')

    def test_calendar_views(self):
        self.client.force_login(self.staff)
        for vista, extra in [
            ('mensual', {'mes': '2026-12'}),
            ('semanal', {'fecha': '2026-12-28'}),
            ('diario', {'fecha': '2026-12-28'}),
        ]:
            res = self.client.get(reverse('panel:dashboard'), {'vista': vista, **extra})
            self.assertEqual(res.status_code, 200)
            self.assertContains(res, 'Tour Prueba')

    def test_auto_slug_without_field_in_panel(self):
        self.client.force_login(self.staff)
        form_page = self.client.get(reverse('panel:tour_create'))
        self.assertNotContains(form_page, 'name="slug"')

        res = self.client.post(
            reverse('panel:tour_create'),
            {
                'title': 'Navegación Lago Llanquihue',
                'price_from': 45000,
                'duration': 'Full Day',
                'departure_point': 'Puerto Montt',
                'short_description': 'Paseo en lancha',
                'description': 'Detalle completo',
                'order': 1,
                'is_active': True,
            },
        )
        self.assertEqual(res.status_code, 302)
        created = Tour.objects.get(title='Navegación Lago Llanquihue')
        self.assertEqual(created.slug, 'navegacion-lago-llanquihue')

        # Segundo tour con mismo nombre genera slug único automático
        dup = Tour.objects.create(
            title='Navegación Lago Llanquihue',
            price_from=50000,
            short_description='Otro',
            description='Detalle',
        )
        self.assertEqual(dup.slug, 'navegacion-lago-llanquihue-2')

    def test_destination_toggle_and_auto_seo(self):
        self.client.force_login(self.staff)
        form_page = self.client.get(reverse('panel:destinations'))
        self.assertNotContains(form_page, 'name="seo_title"')
        self.assertNotContains(form_page, 'name="seo_description"')

        dest = Destination.objects.create(name='Frutillar', is_active=True)
        self.assertIn('Frutillar', dest.seo_title)
        self.assertIn('Puerto Montt', dest.seo_description)

        res = self.client.post(reverse('panel:destination_toggle', kwargs={'pk': dest.pk}))
        self.assertEqual(res.status_code, 302)
        dest.refresh_from_db()
        self.assertFalse(dest.is_active)

    def test_booking_confirm_payment_transfer(self):
        self.client.force_login(self.staff)
        res = self.client.post(reverse('panel:booking_confirm_payment', kwargs={'pk': self.booking.pk}))
        self.assertEqual(res.status_code, 302)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.payment_status, 'paid')
        self.assertEqual(self.booking.status, 'confirmed')
        self.assertEqual(self.booking.payment_method, 'transfer')
        self.assertTrue(self.booking.payment_ref.startswith('TRANSF-'))

    def test_auto_translate_tour_with_mocked_gemini(self):
        self.client.force_login(self.staff)
        mock_response_body = {
            'candidates': [{
                'content': {
                    'parts': [{
                        'text': json.dumps({
                            'title': 'Tenglo Island Tour',
                            'duration': 'Half Day',
                            'departure_point': 'Puerto Montt Waterfront',
                            'short_description': 'Scenic boat trip to Tenglo Island.',
                            'description': 'Full guided visit to Tenglo Island.',
                            'includes': 'Boat transfer\nLocal guide',
                            'not_includes': 'Lunch',
                        }),
                    }],
                },
            }],
        }
        mock_cm = MagicMock()
        mock_cm.__enter__.return_value.read.return_value = json.dumps(mock_response_body).encode('utf-8')

        with patch.dict(os.environ, {'GEMINI_API_KEY': 'fake-key'}), \
                patch('tours.translator.urllib.request.urlopen', return_value=mock_cm) as mock_open:
            res = self.client.post(
                reverse('panel:tour_create'),
                {
                    'title': 'Tour Isla Tenglo',
                    'price_from': 25000,
                    'duration': 'Medio Día',
                    'departure_point': 'Costanera Puerto Montt',
                    'short_description': 'Paseo en bote a Isla Tenglo.',
                    'description': 'Visita guiada completa a Isla Tenglo.',
                    'includes': 'Traslado en bote\nGuía local',
                    'not_includes': 'Almuerzo',
                    'order': 5,
                    'is_active': True,
                },
            )
        self.assertEqual(res.status_code, 302)
        self.assertTrue(mock_open.called)
        created = Tour.objects.get(title='Tour Isla Tenglo')
        self.assertEqual(created.title_en, 'Tenglo Island Tour')
        self.assertEqual(created.short_description_en, 'Scenic boat trip to Tenglo Island.')

        # Public English page uses DB translation
        page_en = self.client.get(reverse('tours:tour_detail', kwargs={'slug': created.slug}) + '?lang=en')
        self.assertContains(page_en, 'Tenglo Island Tour')

    def test_auto_translate_skips_without_api_key(self):
        from tours.translator import auto_translate_tour
        with patch.dict(os.environ, {'GEMINI_API_KEY': ''}, clear=False):
            result = auto_translate_tour(self.tour)
        self.assertFalse(result)
        self.tour.refresh_from_db()
        self.assertEqual(self.tour.title_en, '')
