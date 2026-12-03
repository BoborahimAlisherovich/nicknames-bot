"""Premium text styles built from the same case-aware Unicode style engine."""
from . import nick_styles


CATEGORY_STYLES = {
    "gothic": ("Fraktur", "Bold Fraktur"),
    "cursive": ("Script", "Bold Script"),
    "bold": ("Bold", "Sans Bold", "Bold Italic"),
    "italic": ("Italic", "Sans Italic", "Sans Bold Italic"),
    "script": ("Script", "Bold Script"),
    "double": ("Double",),
    "mono": ("Mono",),
    "circled": ("Circled", "Black Circle", "Squared"),
    "flipped": ("Teskari",),
    "asian": ("Asia", "Cyber", "Magic"),
}

FONT_CATEGORIES = list(CATEGORY_STYLES)


def get_all_font_categories():
    return FONT_CATEGORIES


def get_font_by_category(text, category, count=5):
    allowed = set(CATEGORY_STYLES.get(category, ()))
    if not allowed:
        return []
    results = [value for label, value in nick_styles.fonts(text) if label in allowed]
    return results[:count] if count else results


def get_premium_font_styles(text, count=10):
    results = []
    for label, value in nick_styles.fonts(text):
        if value not in results:
            results.append(value)
    return results[:count] if count else results


def transform_text_to_font(text, style):
    results = get_font_by_category(text, style, count=1)
    return results[0] if results else text
