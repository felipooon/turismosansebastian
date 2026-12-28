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
        self.assertEqual(self.client.get('/sitemap.xml').status_code, 200)
        self.assertEqual(self.client.get('/robots.txt').status_code, 200)
        self.assertEqual(self.client.get('/web/').status_code, 301)
        self.assertEqual(self.client.get('/web/buscador/').status_code, 301)
