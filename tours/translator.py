"""Automatic Spanish -> English translation using the Gemini REST API (zero extra dependencies)."""

import json
import logging
import os
import urllib.error
import urllib.request

logger = logging.getLogger(__name__)

DEFAULT_GEMINI_MODEL = 'gemini-2.5-flash'
REQUEST_TIMEOUT_SECONDS = 8

TOUR_TRANSLATION_MAP = [
    ('title', 'title_en'),
    ('duration', 'duration_en'),
    ('departure_point', 'departure_point_en'),
    ('short_description', 'short_description_en'),
    ('description', 'description_en'),
    ('includes', 'includes_en'),
    ('not_includes', 'not_includes_en'),
    ('itinerary', 'itinerary_en'),
]

DESTINATION_TRANSLATION_MAP = [
    ('name', 'name_en'),
    ('summary', 'summary_en'),
]


def is_gemini_configured():
    return bool(os.environ.get('GEMINI_API_KEY', '').strip())


def translate_fields_to_english(fields):
    """Translate a dict of {key: spanish_text} into English via Gemini API.

    Returns a dict with the same keys, or None if GEMINI_API_KEY is missing or the call fails.
    """
    api_key = os.environ.get('GEMINI_API_KEY', '').strip()
    if not api_key or not fields:
        return None

    model = os.environ.get('GEMINI_MODEL', DEFAULT_GEMINI_MODEL).strip() or DEFAULT_GEMINI_MODEL
    url = f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}'

    prompt = (
        'Translate the following Chilean tourism website fields from Spanish to natural, welcoming English. '
        'Preserve Chilean proper nouns and place names (e.g., Chiloé, Saltos del Petrohué, Volcán Osorno, '
        'Palafitos, Hornopirén, Cucao, Chepu, Tagua Tagua, Puerto Montt, Puerto Varas, Frutillar, '
        'Carretera Austral, Puyehue, Llanquihue). Preserve line breaks inside multi-line fields. '
        'Return ONLY a JSON object with the exact same keys.\n\n'
        f'{json.dumps(fields, ensure_ascii=False)}'
    )

    payload = {
        'contents': [{'parts': [{'text': prompt}]}],
        'generationConfig': {
            'responseMimeType': 'application/json',
            'temperature': 0.2,
        },
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json'},
        method='POST',
    )

    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT_SECONDS) as resp:
            data = json.loads(resp.read().decode('utf-8'))
        text = data['candidates'][0]['content']['parts'][0]['text']
        translated = json.loads(text)
        if isinstance(translated, dict):
            return {k: str(v).strip() for k, v in translated.items() if k in fields and v is not None}
    except (urllib.error.URLError, TimeoutError, KeyError, IndexError, json.JSONDecodeError, ValueError) as exc:
        logger.warning('Gemini translation failed: %s', exc)
    return None


def _auto_translate_instance(instance, field_map, force=False):
    to_translate = {}
    target_by_src = {}
    for src, dst in field_map:
        src_val = (getattr(instance, src, '') or '').strip()
        dst_val = (getattr(instance, dst, '') or '').strip()
        if src_val and (force or not dst_val):
            to_translate[src] = src_val
            target_by_src[src] = dst

    if not to_translate:
        return False

    translated = translate_fields_to_english(to_translate)
    if not translated:
        return False

    updated_fields = []
    for src, val in translated.items():
        dst = target_by_src[src]
        field_obj = instance._meta.get_field(dst)
        max_len = getattr(field_obj, 'max_length', None)
        if max_len:
            val = val[:max_len]
        setattr(instance, dst, val)
        updated_fields.append(dst)

    if updated_fields:
        instance.save(update_fields=updated_fields)
        return True
    return False


def auto_translate_tour(tour, force=False):
    """Translate empty English fields on a Tour using Gemini API."""
    return _auto_translate_instance(tour, TOUR_TRANSLATION_MAP, force=force)


def auto_translate_destination(destination, force=False):
    """Translate empty English fields on a Destination using Gemini API."""
    return _auto_translate_instance(destination, DESTINATION_TRANSLATION_MAP, force=force)
