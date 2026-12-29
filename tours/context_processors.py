from .i18n import get_lang, get_strings
from .models import Destination, SiteSettings


def site_settings(request):
    settings_obj = SiteSettings.objects.first()
    destinations = Destination.objects.filter(is_active=True)
    if request.path.startswith(('/panel/', '/admin/')):
        lang = 'es'
    else:
        lang = get_lang(request)
    return {
        'site_settings': settings_obj,
        'nav_destinations': destinations,
        'lang': lang,
        'is_en': lang == 'en',
        't': get_strings(lang, settings_obj),
    }
