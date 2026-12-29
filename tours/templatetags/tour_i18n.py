from django import template
from tours.i18n import DESTINATION_EN, TOUR_EN

register = template.Library()


@register.filter
def tr_tour(tour, field_and_lang):
    """Return translated tour field if lang=='en', preferring DB *_en fields."""
    field, _, lang = field_and_lang.partition(':')
    if lang == 'en':
        db_val = (getattr(tour, f'{field}_en', '') or '').strip()
        if db_val:
            return db_val
        if tour.slug in TOUR_EN and field in TOUR_EN[tour.slug]:
            return TOUR_EN[tour.slug][field]
    return getattr(tour, field, '')


@register.simple_tag
def tour_field(tour, field, lang='es'):
    if lang == 'en':
        db_val = (getattr(tour, f'{field}_en', '') or '').strip()
        if db_val:
            return db_val
        data = TOUR_EN.get(tour.slug)
        if data and field in data:
            return data[field]
    if field == 'includes_list':
        return tour.includes_list()
    if field == 'not_includes_list':
        return tour.not_includes_list()
    return getattr(tour, field, '')


@register.simple_tag
def tour_list_field(tour, field, lang='es'):
    if lang == 'en':
        db_val = (getattr(tour, f'{field}_en', '') or '').strip()
        if db_val:
            return [line.strip() for line in db_val.splitlines() if line.strip()]
        data = TOUR_EN.get(tour.slug)
        if data and field in data:
            return data[field]
    if field == 'includes':
        return tour.includes_list()
    if field == 'not_includes':
        return tour.not_includes_list()
    return []


@register.simple_tag
def dest_name(dest, lang='es'):
    if lang == 'en' and dest:
        db_val = (getattr(dest, 'name_en', '') or '').strip()
        if db_val:
            return db_val
        data = DESTINATION_EN.get(dest.slug)
        if data and data.get('name'):
            return data['name']
    return dest.name if dest else ''


@register.simple_tag
def dest_summary(dest, lang='es'):
    if lang == 'en' and dest:
        db_val = (getattr(dest, 'summary_en', '') or '').strip()
        if db_val:
            return db_val
    return dest.summary if dest else ''
