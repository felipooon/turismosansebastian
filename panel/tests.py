from datetime import date
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from tours.models import BookingInquiry, SiteSettings, Tour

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
