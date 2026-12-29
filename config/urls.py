from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.views.generic import RedirectView
from tours.sitemaps import DestinationSitemap, StaticViewSitemap, TourSitemap

sitemaps = {
    'static': StaticViewSitemap,
    'destinations': DestinationSitemap,
    'tours': TourSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('panel/', include('panel.urls')),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    # Redirecciones 301 desde la antigua estructura /web/ para preservar SEO
    path('web/', RedirectView.as_view(url='/', permanent=True)),
    path('web/buscador/', RedirectView.as_view(url='/destinos/', permanent=True)),
    path('', include('tours.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
