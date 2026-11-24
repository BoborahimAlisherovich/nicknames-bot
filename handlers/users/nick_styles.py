"""Lokal nik dvigateli: shriftlar, bezaklar va aralash dizaynlar (API'siz, bir zumda)."""
import random
import string
import unicodedata

UP, LO = string.ascii_uppercase, string.ascii_lowercase


def _math(prefix: str, digits: str | None = None) -> dict:
    """Unicode matematik alifbosidan harf xaritasi (bo'shliqlar letterlike belgilar bilan)."""
    m = {}
    for case, letters in (("CAPITAL", UP), ("SMALL", LO)):
        for ch in letters:
            for name in (f"{prefix} {case} {ch.upper()}",
                         f"{prefix.replace('MATHEMATICAL ', '').replace('FRAKTUR', 'BLACK-LETTER')} {case} {ch.upper()}",
                         f"{prefix.replace('MATHEMATICAL ', '')} {case} {ch.upper()}"):
                try:
                    m[ch] = unicodedata.lookup(name)
                    break
                except KeyError:
                    pass
    if prefix == "MATHEMATICAL ITALIC":
        m["h"] = "ℎ"
    if digits:
        for i, d in enumerate("0123456789"):
            try:
                m[d] = unicodedata.lookup(f"{digits} DIGIT {unicodedata.name(d).split()[-1]}")
            except KeyError:
                pass
    return m


def _named(fmt_up: str, fmt_lo: str | None = None) -> dict:
    m = {}
    for ch in UP + LO:
        fmt = fmt_up if ch.isupper() or not fmt_lo else fmt_lo
        try:
            m[ch] = unicodedata.lookup(fmt.format(ch.upper()))
        except KeyError:
            pass
    return m


def _zip(chars: str) -> dict:
    m = dict(zip(LO, chars))
    m.update({u: c for u, c in zip(UP, chars)})
    return m


FONTS: list[tuple[str, dict]] = [
    ("Bold", _math("MATHEMATICAL BOLD", "MATHEMATICAL BOLD")),
    ("Italic", _math("MATHEMATICAL ITALIC")),
    ("Bold Italic", _math("MATHEMATICAL BOLD ITALIC")),
    ("Script", _math("MATHEMATICAL SCRIPT")),
    ("Bold Script", _math("MATHEMATICAL BOLD SCRIPT")),
    ("Fraktur", _math("MATHEMATICAL FRAKTUR")),
    ("Bold Fraktur", _math("MATHEMATICAL BOLD FRAKTUR")),
    ("Double", _math("MATHEMATICAL DOUBLE-STRUCK", "MATHEMATICAL DOUBLE-STRUCK")),
    ("Sans", _math("MATHEMATICAL SANS-SERIF", "MATHEMATICAL SANS-SERIF")),
    ("Sans Bold", _math("MATHEMATICAL SANS-SERIF BOLD", "MATHEMATICAL SANS-SERIF BOLD")),
    ("Sans Italic", _math("MATHEMATICAL SANS-SERIF ITALIC")),
    ("Sans Bold Italic", _math("MATHEMATICAL SANS-SERIF BOLD ITALIC")),
    ("Mono", _math("MATHEMATICAL MONOSPACE", "MATHEMATICAL MONOSPACE")),
    ("Circled", _named("CIRCLED LATIN CAPITAL LETTER {}", "CIRCLED LATIN SMALL LETTER {}")),
    ("Black Circle", _named("NEGATIVE CIRCLED LATIN CAPITAL LETTER {}")),
    ("Squared", _named("SQUARED LATIN CAPITAL LETTER {}")),
    ("Black Square", _named("NEGATIVE SQUARED LATIN CAPITAL LETTER {}")),
    ("Bracket", _named("PARENTHESIZED LATIN SMALL LETTER {}", "PARENTHESIZED LATIN SMALL LETTER {}")),
    ("Wide", _named("FULLWIDTH LATIN CAPITAL LETTER {}", "FULLWIDTH LATIN SMALL LETTER {}")),
    ("Small Caps", _zip("ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢ")),
    ("Mini", _zip("ᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖᑫʳˢᵗᵘᵛʷˣʸᶻ")),
    ("Asia", _zip("卂乃匚ᗪ乇千Ꮆ卄丨ﾌҜㄥ爪几ㄖ卩Ɋ尺丂ㄒㄩᐯ山乂ㄚ乙")),
    ("Cyber", _zip("ΛBᄃDΣFGΉIJKᄂMПӨPQЯƧƬЦVЩXYZ")),
    ("Magic", _zip("ꍏꌃꏳꀷꏂꎇꁅꀍꀤ꒻ꀘ꒒ꎭꈤꂦᖘꆰꋪꌚ꓄ꀎ꒦ꅐꉧꌩꁴ")),
    ("Lux", _zip("ąცƈɖɛʄɠɧıʝƙƖɱŋơ℘զཞʂɬų۷ῳҳყʑ")),
]
COMBINING = [("Chizilgan", "̶"), ("Tagchiziq", "̲"), ("Qiya", "̸"), ("Nuqtali", "̤")]
FLIP = dict(zip(LO + UP, "ɐqɔpǝɟƃɥᴉɾʞlɯuodbɹsʇnʌʍxʎz" + "∀ᗺƆᗡƎℲ⅁HIſꓘ˥WNOԀῸᴚS⊥∩ΛMX⅄Z"))

FRAMES = [
    # Free designs lean on legibility and spacing instead of stacking symbols.
    "『{}』", "【{}】", "《{}》", "⟦ {} ⟧", "「{}」", "〈{}〉", "• {} •",
    "✦ {} ✦", "⋆ {} ⋆", "☾ {} ☽", "♡ {} ♡", "❀ {} ❀", "↟ {} ↟",
    "— {} —", "⌜ {} ⌟", "⌞ {} ⌝", "⟡ {} ⟡", "𓆩 {} 𓆪", "༺ {} ༻",
    "꧁ {} ꧂", "♛ {} ♛", "亗 {} 亗", "乂 {} 乂", "⚡ {} ⚡", "☯ {} ☯",
    "✧･ﾟ {} ﾟ･✧", "⋆｡°✩ {} ✩°｡⋆", "-ˋˏ {} ˎˊ-", "{} ™", "{} ࿐",
    "ᴹᴿ᭄{}", "♚ {} ♚", "☼ {} ☼", "⫷ {} ⫸", "❦ {} ❦", "꧁༺ {} ༻꧂",
]

# Premium recipes are art-directed combinations: restrained frames, deliberate
# spacing, and a small set of contrasting Unicode alphabets. These are Unicode
# styles (not installed font files), so they work when copied into Telegram.
PREMIUM_RECIPES = [
    ("Noir", "𓆩 {} · VANTA 𓆪", "Fraktur"),
    ("Editorial", "『 {} 』 ᴇᴅɪᴛɪᴏɴ 01", "Bold"),
    ("Monogram", "♛ {} · ᴇʟɪᴛᴇ ♛", "Double"),
    ("Orbit", "⟡ {} / ᴏʀʙɪᴛ ⟡", "Italic"),
    ("Atelier", "༺ {} · ᴍᴀɪsᴏɴ ༻", "Script"),
    ("Signal", "⌜ {} ⌟ ᴘʀɪᴍᴇ", "Sans Bold"),
    ("Chrome", "⫷ {} // X ⫸", "Bold Italic"),
    ("Silk", "❦ {} · ᴠᴇʟᴏᴜʀ ❦", "Bold Script"),
    ("Minimal", "— {} · 01 —", "Mono"),
    ("Royal", "꧁ {} · ᴅʏɴᴀsᴛʏ ꧂", "Bold Fraktur"),
    ("Halo", "☾ {} · ᴀᴜʀᴀ ☽", "Sans Italic"),
    ("Gallery", "【 {} 】 ᴄᴏʟʟᴇᴄᴛɪᴏɴ", "Small Caps"),
    ("Neon", "✦ {} · ɴᴇᴏɴ ᴄᴏʀᴇ ✦", "Sans Bold Italic"),
    ("Archive", "⟦ {} · ᴠᴏʟ. 01 ⟧", "Italic"),
    ("Luxe", "♚ {} · ɴᴏ. 01 ♚", "Double"),
]


def apply(name: str, mapping: dict) -> str:
    return "".join(mapping.get(ch, ch) for ch in name)


def preserve_initial_capital(source: str, result: str) -> str:
    """Keep the user's initial capitalization after Unicode styling."""
    first_source = next((ch for ch in source.strip() if ch.isalpha()), "")
    if not first_source or not first_source.isupper():
        return result
    for index, ch in enumerate(result):
        if ch.isalpha():
            upper = ch.upper()
            # Some Unicode alphabets (such as small caps) have no uppercase
            # counterpart. Use the original capital for that first glyph.
            if upper == ch:
                upper = first_source.upper()
            return result[:index] + upper + result[index + 1:]
    return result


def fonts(name: str) -> list[tuple[str, str]]:
    out = [(label, preserve_initial_capital(name, apply(name, m))) for label, m in FONTS]
    out += [(label, preserve_initial_capital(name, "".join(ch + mark if ch != " " else ch for ch in name)))
            for label, mark in COMBINING]
    flipped = "".join(FLIP.get(ch, ch) for ch in reversed(name))
    out.append(("Teskari", preserve_initial_capital(name, flipped)))
    return out


def frames(name: str) -> list[tuple[str, str]]:
    return [("", preserve_initial_capital(name, f.format(name))) for f in FRAMES]


def mix(name: str, seed: str, n: int = 30) -> list[tuple[str, str]]:
    """Premium, readable designs with stable per-user refresh variation."""
    rnd = random.Random(seed)
    recipes = PREMIUM_RECIPES[:]
    rnd.shuffle(recipes)
    font_map = dict(FONTS)
    out = []
    for label, frame, font_name in recipes:
        styled = apply(name, font_map[font_name])
        out.append((label, preserve_initial_capital(name, frame.format(styled))))
    # A second pass offers a clean signature form for the same art direction.
    for label, frame, font_name in recipes:
        if len(out) >= n:
            break
        out.append((f"{label} · Signature", preserve_initial_capital(name, frame.format(name))))
    return out[:n]


SECTIONS = {
    "font": ("🔤 Shriftlar", "O'qilishi oson Unicode uslublari"),
    "frame": ("✨ Bezakli", "Sodda, chiroyli ramkalar"),
    "mix": ("👑 Premium dizayn · 10 ⭐", "Maxsus tanlangan shrift va kompozitsiyalar"),
}


def build(kind: str, name: str, seed: str = "0") -> list[tuple[str, str]]:
    if kind == "font":
        return fonts(name)
    if kind == "frame":
        return frames(name)
    return mix(name, f"{name}:{seed}")
