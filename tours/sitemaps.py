from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Tour


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return ['tours:home', 'tours:tour_list']

    def location(self, item):
        return reverse(item)


class TourSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.9

    def items(self):
        return Tour.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at
