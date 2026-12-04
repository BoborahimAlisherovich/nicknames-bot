"""Lokal nik dvigateli: shriftlar, bezaklar va premium dizaynlar (API'siz, bir zumda).

Telegram matnni faqat o'z shriftida ko'rsatadi, shuning uchun Google Fonts kabi shrift
fayllari (TTF) nik yoki xabarda ishlamaydi. Bu yerdagi "shriftlar" — Unicode harf
uslublari: ular nusxalanganda ham Telegram ismi, bio va xabarlarda o'z ko'rinishini saqlaydi.

STYLES — jami 70 ta uslub: avval eskilari (oldingi tartibda), keyin yangilari.
"""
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


def _zip(lower: str, upper: str | None = None) -> dict:
    """26 ta belgidan xarita. upper berilmasa katta harflar ham shu belgilarga o'tadi."""
    lower_chars, upper_chars = list(lower), list(upper or lower)
    assert len(lower_chars) == 26 and len(upper_chars) == 26, (lower, upper)
    m = dict(zip(LO, lower_chars))
    m.update(zip(UP, upper_chars))
    return m


# Harf almashtiriladigan alifbolar. Birinchi 25 tasi — eski uslublar (tartibi o'zgarmagan).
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
    # --- yangi alifbolar (mashhur "fancy text" uslublari) ---
    ("Fancy", _zip("αв¢∂єƒgнιנкℓмησρqяѕтυνωχуz")),
    ("Thai", _zip("ค๒ς๔єŦﻮђเןкɭ๓ภ๏קợгรՇยשฬאץչ")),
    ("Squiggle", _zip("ǟɮƈɖɛʄɢɦɨʝӄʟʍռօքզʀֆȶʊʋաӼʏʐ")),
    ("Cherokee", _zip("ᏗᏰፈᎴᏋᎦᎶᏂᎥᏠᏦᏝᎷᏁᎧᎮᎤᏒᏕᏖᏬᏉᏇጀᎩፚ")),
    ("Habasha", _zip("ልጌርዕቿቻኗዘጎጋጕረጠክዐየዒዪነፕሁሀሠሸሃጊ")),
    ("Kanada", _zip("ᗩᗷᑕᗪEᖴGᕼIᒍKᒪᗰᑎOᑭᑫᖇᔕTᑌᐯᗯ᙭Yᘔ")),
    ("Yapon", _zip("ﾑ乃ᄃり乇ｷムんﾉﾌズﾚﾶ刀のｱゐ尺丂ｲひ√Wﾒﾘ乙")),
    ("Bent", _zip("ąҍçժҽƒցհíʝҟӀʍղօքզɾʂէմѵա×վՀ")),
    ("Estetik", _zip("ꪖ᥇ᥴᦔꫀᠻᧁꫝ꠸꠹ᛕꪶꪑꪀꪮρꪇ᥅ᦓꪻꪊꪜ᭙᥊ꪗƺ")),
    ("Tilsim", _zip("ƛƁƇƊЄƑƓӇƖʆƘԼMƝƠƤƢƦƧƬƲƔƜҲƳȤ")),
    ("Yulduz", _zip("αɓ૮∂εƒɠɦเʝҡℓɱɳσρφ૨รƭµѵωאყƶ")),
    ("Valyuta", _zip("₳฿₵ĐɆ₣₲ⱧłJ₭Ⱡ₥₦Ø₱QⱤ₴₮ɄV₩ӾɎⱫ")),
    ("Chiziqli", _zip("ⱥƀȼđɇƒǥħɨɉꝁłɱnøᵽꝗɍsŧᵾvⱳxɏƶ", "ȺɃȻĐɆƑǤĦƗɈꝀŁⱮNØⱣꝖɌSŦɄVⱲXɎƵ")),
    ("Kirill", _zip("аъсↁэfБЂіјкlмиорqѓѕтцvшхЎz", "ДБҀↁЄFБНІЈЌLМИФРQЯЅГЦVЩЖЧZ")),
    ("Sehrgar", _zip("ꋫꃃꏸꁕꍟꄘꁍꑛꂑꀭꀗ꒒ꁒꁹꆂꉣꁸ꒓ꌚ꓅ꐇꏝꅐꇓꐟꁴ")),
]
_FONT_MAP = dict(FONTS)

# Har bir harf ustiga/ostiga qo'yiladigan belgilar. Birinchi 4 tasi — eski uslublar.
COMBINING = [
    ("Chizilgan", "̶"), ("Tagchiziq", "̲"), ("Qiya", "̸"), ("Nuqtali", "̤"),
    ("Ikki tagchiziq", "̳"), ("Ustchiziq", "̅"), ("Ramkali", "̲̅"), ("To'lqinli", "̴"),
    ("Mavjli", "̰"), ("Iksli", "͓"), ("Sehrli", "҉"), ("Ikki nuqta", "̈"),
    ("Urg'uli", "́"), ("Halqali", "̊"), ("Strelkali", "͎"), ("Qushcha", "̼"),
    ("Nuqta ust", "̇"), ("Qisqa qiya", "̷"),
]

FLIP = dict(zip(LO + UP, "ɐqɔpǝɟƃɥᴉɾʞlɯuodbɹsʇnʌʍxʎz" + "∀ᗺƆᗡƎℲ⅁HIſꓘ˥WNOԀῸᴚS⊥∩ΛMX⅄Z"))
MIRROR = _zip("ɒdɔbɘʇϱʜiįʞlmnoqpɿƨƚυvwxγz", "AᙠƆᗡƎꟻᎮHIႱꓘ⅃MИOꟼỌЯƧTUVWXYƸ")
GLITCH_MARKS = ["̷̛̖", "̵̡̝", "̶̢̘", "̴̨̺", "̸̧̜"]


def apply(name: str, mapping: dict) -> str:
    return "".join(mapping.get(ch, ch) for ch in name)


def _per_char(name: str, fn) -> str:
    """Bo'shliqlarga tegmasdan har bir belgiga fn qo'llaydi."""
    return "".join(ch if ch.isspace() else fn(ch, i) for i, ch in enumerate(name))


def _between(sep: str):
    return lambda name: " ".join(sep.join(word) for word in name.split(" "))


def _wrap(left: str, right: str):
    return lambda name: _per_char(name, lambda ch, _: f"{left}{ch}{right}")


def _marks(mark: str):
    return lambda name: _per_char(name, lambda ch, _: ch + mark)


def _flag(name: str) -> str:
    # Regional harflar yonma-yon tursa bayroqqa aylanadi (🇺🇿), shuning uchun orasiga
    # ko'rinmas ajratgich qo'yiladi.
    out = []
    for ch in name:
        if ch.isascii() and ch.isalpha():
            out.append(chr(0x1F1E6 + ord(ch.lower()) - ord("a")) + "​")
        else:
            out.append(ch)
    return "".join(out).rstrip("​")


def _vaporwave(name: str) -> str:
    wide = apply(name, _FONT_MAP["Wide"])
    return "   ".join(" ".join(word) for word in wide.split(" "))


STYLES: list[tuple[str, object]] = (
    # --- eski 30 ta uslub ---
    [(label, (lambda m: lambda s: apply(s, m))(m)) for label, m in FONTS[:25]]
    + [(label, _marks(mark)) for label, mark in COMBINING[:4]]
    + [("Teskari", lambda s: "".join(FLIP.get(ch, ch) for ch in reversed(s)))]
    # --- yangi 40 ta uslub ---
    + [(label, (lambda m: lambda s: apply(s, m))(m)) for label, m in FONTS[25:]]
    + [("Ko'zgu", lambda s: "".join(MIRROR.get(ch, ch) for ch in reversed(s))),
       ("Bayroq", _flag),
       ("Glitch", lambda s: _per_char(s, lambda ch, i: ch + GLITCH_MARKS[i % len(GLITCH_MARKS)]))]
    + [(label, _marks(mark)) for label, mark in COMBINING[4:]]
    + [("Keng", _between(" ")), ("Vaporwave", _vaporwave), ("Yurakli", _between("♥")),
       ("Yulduzli", _between("★")), ("Uchqunli", _between("✧")), ("Gulli", _between("✿")),
       ("Nuqta-nuqta", _between("·")), ("Qavsli", _wrap("【", "】"))]
)
# Teskari/ko'zgu uslublarda matn orqadan o'qiladi - bosh harfni tiklash kerak emas.
_NO_CAPITAL = {"Teskari", "Ko'zgu", "Bayroq"}


def _caseless_small_latin(ch: str) -> bool:
    """Katta shakli yo'q kichik lotin belgisi (small caps ʜ, yuqori indeks ʰ)."""
    return unicodedata.name(ch, "").startswith(("LATIN LETTER SMALL CAPITAL", "MODIFIER LETTER SMALL"))


def preserve_initial_capital(source: str, result: str) -> str:
    """Foydalanuvchi ismi katta harfdan boshlansa, uslubdagi birinchi harf ham katta bo'lsin.

    Matematik alifbolar (𝐇, ℋ, 𝕳 ...) katta harfni o'zi beradi - ularga tegilmaydi.
    Faqat katta shakli yo'q kichik lotin belgilari (ʜ, ʰ) oddiy bosh harfga almashtiriladi.
    """
    first_source = next((ch for ch in source.strip() if ch.isalpha()), "")
    if not first_source or not first_source.isupper():
        return result
    for index, ch in enumerate(result):
        if ch.isalpha():
            upper = ch.upper()
            if upper != ch and len(upper) == 1:
                return result[:index] + upper + result[index + 1:]
            if _caseless_small_latin(ch):
                return result[:index] + first_source.upper() + result[index + 1:]
            return result
    return result


def style(name: str, label: str) -> str:
    """Ismni bitta uslubda yozadi (premium dizaynlar va boshqa modullar uchun)."""
    fn = dict(STYLES)[label]
    result = fn(name)
    return result if label in _NO_CAPITAL else preserve_initial_capital(name, result)


def fonts(name: str) -> list[tuple[str, str]]:
    out = []
    for label, fn in STYLES:
        result = fn(name)
        out.append((label, result if label in _NO_CAPITAL else preserve_initial_capital(name, result)))
    return out


FRAMES = [
    # Free designs lean on legibility and spacing instead of stacking symbols.
    "『{}』", "【{}】", "《{}》", "⟦ {} ⟧", "「{}」", "〈{}〉", "• {} •",
    "✦ {} ✦", "⋆ {} ⋆", "☾ {} ☽", "♡ {} ♡", "❀ {} ❀", "↟ {} ↟",
    "— {} —", "⌜ {} ⌟", "⌞ {} ⌝", "⟡ {} ⟡", "𓆩 {} 𓆪", "༺ {} ༻",
    "꧁ {} ꧂", "♛ {} ♛", "亗 {} 亗", "乂 {} 乂", "⚡ {} ⚡", "☯ {} ☯",
    "✧･ﾟ {} ﾟ･✧", "⋆｡°✩ {} ✩°｡⋆", "-ˋˏ {} ˎˊ-", "{} ™", "{} ࿐",
    "ᴹᴿ᭄{}", "♚ {} ♚", "☼ {} ☼", "⫷ {} ⫸", "❦ {} ❦", "꧁༺ {} ༻꧂",
]

# Premium dizaynlar: shrift + kompozitsiya. Ro'yxat "eng zo'ri birinchi" tartibida —
# to'lovdan so'ng foydalanuvchi birinchi sahifada eng kuchli variantlarni ko'radi.
PREMIUM_RECIPES = [
    ("Royal", "꧁༺ {} ༻꧂", "Bold Script"),
    ("King", "♛ {} ♛ ᴷᴵᴺᴳ", "Bold Fraktur"),
    ("VIP", "『ᴠɪᴘ』{} ✓", "Sans Bold"),
    ("Legend", "★彡 {} 彡★", "Bold Italic"),
    ("Shadow", "𓆩☬𓆪 {} 𓆩☬𓆪", "Fraktur"),
    ("Boss", "亗 {} 亗 ᴮᴼˢˢ", "Double"),
    ("Mister", "ᴹᴿ᭄ {} ✿", "Bold Script"),
    ("Sniper", "▄︻デ {} ══━一", "Sans Bold"),
    ("Angel", "ʚ♡ɞ {} ʚ♡ɞ", "Script"),
    ("Gamer", "꧁𓊈𒆜 {} 𒆜𓊉꧂", "Sans Bold"),
    ("Turon", "⚜ {} ⚜ ᵁᶻ", "Bold Fraktur"),
    ("Aesthetic", "⋆˚࿔ {} 𝜗𝜚˚⋆", "Estetik"),
    ("Official", "{} ✓ ᴼᶠᶠᶦᶜᶦᵃˡ", "Sans Bold"),
    ("Dark", "⛧ {} ⛧", "Bold Fraktur"),
    ("Love", "ᥫ᭡ {} ᥫ᭡", "Bold Script"),
    ("Samurai", "⚔ {} ⚔ ᴿᴼᴺᴵᴺ", "Yapon"),
    ("Ninja", "×͜× {} ×͜×", "Sans Bold Italic"),
    ("Wings", "꧁☬ {} ☬꧂", "Bold"),
    ("Pharaoh", "𓂀 {} 𓂀", "Bold Fraktur"),
    ("Night", "☾⋆ {} ⋆☽", "Fancy"),
    ("Star", "⋆｡°✩ {} ✩°｡⋆", "Bold Script"),
    ("Ice", "❄ {} ❄", "Double"),
    ("Pulse", "ılıll {} llılı", "Sans Bold"),
    ("Ghost", "▓▒░ {} ░▒▓", "Mono"),
    ("Magic", "✧･ﾟ {} ﾟ･✧", "Sehrgar"),
    ("Sakura", "❀ {} ❀ ˢᵃᵏᵘʳᵃ", "Yapon"),
    ("Wave", "≋ {} ≋", "Squiggle"),
    ("Cute", "ʕ•ᴥ•ʔ {} ♡", "Kanada"),
    ("Cyber", "⟦ {} ⟧ ⌁ ᴄʏʙᴇʀ", "Cyber"),
    ("Thai", "꧁ {} ꧂", "Thai"),
    # Oldingi versiyadagi premium dizaynlar ham saqlangan
    ("Noir", "𓆩 {} · VANTA 𓆪", "Fraktur"),
    ("Editorial", "『 {} 』 ᴇᴅɪᴛɪᴏɴ 01", "Bold"),
    ("Monogram", "♛ {} · ᴇʟɪᴛᴇ ♛", "Double"),
    ("Orbit", "⟡ {} / ᴏʀʙɪᴛ ⟡", "Italic"),
    ("Atelier", "༺ {} · ᴍᴀɪsᴏɴ ༻", "Script"),
    ("Signal", "⌜ {} ⌟ ᴘʀɪᴍᴇ", "Sans Bold"),
    ("Chrome", "⫷ {} // X ⫸", "Bold Italic"),
    ("Silk", "❦ {} · ᴠᴇʟᴏᴜʀ ❦", "Bold Script"),
    ("Minimal", "— {} · 01 —", "Mono"),
    ("Dynasty", "꧁ {} · ᴅʏɴᴀsᴛʏ ꧂", "Bold Fraktur"),
    ("Halo", "☾ {} · ᴀᴜʀᴀ ☽", "Sans Italic"),
    ("Gallery", "【 {} 】 ᴄᴏʟʟᴇᴄᴛɪᴏɴ", "Small Caps"),
    ("Neon", "✦ {} · ɴᴇᴏɴ ᴄᴏʀᴇ ✦", "Sans Bold Italic"),
    ("Archive", "⟦ {} · ᴠᴏʟ. 01 ⟧", "Italic"),
    ("Luxe", "♚ {} · ɴᴏ. 01 ♚", "Double"),
]

# "Yangi dizaynlar" bosilganda kompozitsiyalar shu shriftlar bilan qayta yig'iladi
PREMIUM_FONTS = ["Bold", "Bold Italic", "Script", "Bold Script", "Fraktur", "Bold Fraktur", "Double",
                 "Sans Bold", "Sans Bold Italic", "Mono", "Small Caps", "Fancy", "Estetik", "Yapon",
                 "Thai", "Squiggle", "Sehrgar", "Cyber"]


def frames(name: str) -> list[tuple[str, str]]:
    return [("", f.format(name)) for f in FRAMES]


def mix(name: str, seed: str = "0") -> list[tuple[str, str]]:
    """Premium dizaynlar. seed "0" — eng zo'rlari birinchi; boshqa seed — yangi kombinatsiyalar."""
    recipes = PREMIUM_RECIPES
    if seed != "0":
        rnd = random.Random(f"{name}:{seed}")
        recipes = [(label, frame, rnd.choice(PREMIUM_FONTS)) for label, frame, _ in recipes]
        rnd.shuffle(recipes)
    # Bosh harf ramkaga emas, ismning o'ziga qo'llanadi
    return [(label, frame.format(style(name, font_name))) for label, frame, font_name in recipes]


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
    return mix(name, seed)
