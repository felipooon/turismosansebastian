from django.core import mail
from django.test import TestCase
from django.urls import reverse
from .models import BookingInquiry, Destination, SiteSettings, Tour


class TourDemoTests(TestCase):
    def setUp(self):
        SiteSettings.objects.create(site_name='Turismo San Sebastián')
        self.dest = Destination.objects.create(name='Chiloé', slug='chiloe')
        self.tour = Tour.objects.create(
            title='Chiloé Full Day',
            slug='chiloe-full-day',
            destination=self.dest,
            price_from=30000,
            duration='Full Day',
            short_description='Tour a Chiloé desde Puerto Montt.',
            description='Descripción completa de Chiloé.',
            image_url='https://example.com/chiloe.jpg',
        )

    def test_home_and_seo_tags(self):
        res = self.client.get(reverse('tours:home'))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Turismo San Sebastián')
        self.assertContains(res, 'meta name="description"')
        self.assertContains(res, 'application/ld+json')
        self.assertContains(res, 'Chiloé Full Day')

    def test_tour_list_filter(self):
        res = self.client.get(reverse('tours:tour_list'), {'destino': 'chiloe'})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Chiloé Full Day')

    def test_tour_detail_and_booking_post(self):
        url = reverse('tours:tour_detail', kwargs={'slug': self.tour.slug})
        res = self.client.get(url)
        self.assertEqual(res.status_code, 200)

        post_res = self.client.post(
            url,
            {
                'full_name': 'Juan Pérez',
                'email': 'juan@example.cl',
                'phone': '+56912345678',
                'adults': 2,
                'children': 1,
                'notes': 'Salida desde centro',
            },
        )
        self.assertEqual(post_res.status_code, 302)
        self.assertEqual(BookingInquiry.objects.count(), 1)

    def test_seo_endpoints_and_redirects(self):
        sitemap_res = self.client.get('/sitemap.xml')
        self.assertEqual(sitemap_res.status_code, 200)
        self.assertContains(sitemap_res, '/destinos/chiloe/')
        self.assertContains(sitemap_res, '/tours/chiloe-full-day/')

        robots_res = self.client.get('/robots.txt')
        self.assertEqual(robots_res.status_code, 200)
        self.assertContains(robots_res, 'OAI-SearchBot')
        self.assertContains(robots_res, 'PerplexityBot')
        self.assertContains(robots_res, 'ClaudeBot')
        self.assertContains(robots_res, 'Disallow: /panel/')
        self.assertContains(robots_res, '/llms.txt')

        llms_res = self.client.get('/llms.txt')
        self.assertEqual(llms_res.status_code, 200)
        self.assertContains(llms_res, 'Turismo San Sebastián')
        self.assertContains(llms_res, 'Chiloé Full Day')

        llms_full_res = self.client.get('/llms-full.txt')
        self.assertEqual(llms_full_res.status_code, 200)
        self.assertContains(llms_full_res, 'Preguntas Frecuentes')
        self.assertContains(llms_full_res, 'Descripción completa de Chiloé.')

        json_res = self.client.get('/api/tours.json')
        self.assertEqual(json_res.status_code, 200)
        data = json_res.json()
        self.assertEqual(data['agency']['city'], 'Puerto Montt')
        self.assertEqual(data['tours'][0]['slug'], 'chiloe-full-day')

        dest_res = self.client.get('/destinos/chiloe/')
        self.assertEqual(dest_res.status_code, 200)
        self.assertContains(dest_res, 'Tours en Chiloé')
        self.assertContains(dest_res, 'BreadcrumbList')

        self.assertEqual(self.client.get('/web/').status_code, 301)
        self.assertEqual(self.client.get('/web/buscador/').status_code, 301)

    def test_structured_data_and_canonical(self):
        home_res = self.client.get(reverse('tours:home'))
        self.assertContains(home_res, 'FAQPage')
        self.assertContains(home_res, 'ItemList')
        self.assertContains(home_res, 'SearchAction')
        self.assertContains(home_res, 'GeoCoordinates')

        detail_url = reverse('tours:tour_detail', kwargs={'slug': self.tour.slug})
        detail_res = self.client.get(f'{detail_url}?fecha=2026-12-30&adultos=3')
        self.assertContains(detail_res, 'TouristTrip')
        self.assertContains(detail_res, 'BreadcrumbList')
        self.assertContains(detail_res, f'<link rel="canonical" href="http://testserver{detail_url}">')

    def test_language_switch_es_en(self):
        # Default Spanish
        home_es = self.client.get(reverse('tours:home'))
        self.assertContains(home_es, 'lang="es-CL"')
        self.assertContains(home_es, 'hreflang="en"')
        self.assertContains(home_es, 'Preguntas Frecuentes')

        # Switch to English via endpoint (session + cookie)
        switch_res = self.client.get(reverse('tours:set_language', kwargs={'lang_code': 'en'}) + '?next=/')
        self.assertEqual(switch_res.status_code, 302)

        home_en = self.client.get(reverse('tours:home'))
        self.assertContains(home_en, 'lang="en"')
        self.assertContains(home_en, 'Frequently Asked Questions')
        self.assertContains(home_en, 'Our Story')
        self.assertContains(home_en, 'Destinations')

        # Direct query param works without session
        self.client.get(reverse('tours:set_language', kwargs={'lang_code': 'es'}))
        tour_en = self.client.get(reverse('tours:tour_detail', kwargs={'slug': self.tour.slug}) + '?lang=en')
        self.assertContains(tour_en, 'Book &amp; Proceed to Payment')
        self.assertContains(tour_en, 'Included')

    def test_checkout_calculation_and_payment_flow(self):
        self.tour.child_price = 18000
        self.tour.save(update_fields=['child_price'])

        detail_url = reverse('tours:tour_detail', kwargs={'slug': self.tour.slug})
        post_res = self.client.post(
            detail_url,
            {
                'full_name': 'Ana Soto',
                'email': 'ana@example.cl',
                'phone': '+56987654321',
                'adults': 2,
                'children': 1,
                'notes': 'Hotel centro',
            },
        )
        self.assertEqual(post_res.status_code, 302)
        booking = BookingInquiry.objects.get(full_name='Ana Soto')
        # 2 * 30000 + 1 * 18000 = 78000
        self.assertEqual(booking.total_amount, 78000)
        self.assertTrue(booking.booking_code.startswith('TSS-'))

        checkout_url = reverse('tours:checkout', kwargs={'booking_code': booking.booking_code})
        checkout_page = self.client.get(checkout_url)
        self.assertEqual(checkout_page.status_code, 200)
        self.assertContains(checkout_page, '$78.000')
        self.assertContains(checkout_page, '$60.000')
        self.assertContains(checkout_page, '$18.000')

        pay_res = self.client.post(checkout_url, {'payment_method': 'flow'})
        self.assertEqual(pay_res.status_code, 302)
        booking.refresh_from_db()
        self.assertEqual(booking.payment_status, 'paid')
        self.assertEqual(booking.status, 'confirmed')
        self.assertTrue(booking.payment_ref.startswith('FLOW-DEMO-'))

        confirm_url = reverse('tours:checkout_confirmation', kwargs={'booking_code': booking.booking_code})
        confirm_page = self.client.get(confirm_url)
        self.assertEqual(confirm_page.status_code, 200)
        self.assertContains(confirm_page, 'Pago confirmado')

        # Verify both emails sent (customer boarding pass + agency notification)
        self.assertEqual(len(mail.outbox), 2)
        customer_mail, agency_mail = mail.outbox[0], mail.outbox[1]
        self.assertEqual(customer_mail.to, ['ana@example.cl'])
        self.assertIn('Tarjeta de Embarque', customer_mail.subject)
        self.assertIn(booking.booking_code, customer_mail.alternatives[0][0])
        self.assertIn('$78.000', customer_mail.alternatives[0][0])
        self.assertEqual(agency_mail.to, ['turismosansebastian12@gmail.com'])
        self.assertIn('PAGADA', agency_mail.subject)
        self.assertIn('Ana Soto', agency_mail.alternatives[0][0])
