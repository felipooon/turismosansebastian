from .models import Destination, SiteSettings


def site_settings(request):
    settings_obj = SiteSettings.objects.first()
    destinations = Destination.objects.filter(is_active=True)
    return {
        'site_settings': settings_obj,
        'nav_destinations': destinations,
    }
