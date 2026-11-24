"""AI va ijodiy nick generatori.

Gemini API orqali haqiqiy AI niklar yaratadi. API kalit bo'lmasa yoki
limit tugasa - lokal ijodiy dvigatel ishga tushadi (bir necha soniyada,
cheksiz va bepul).
"""
import html
import logging
import random
import re

import ssl

import aiohttp
import certifi

_SSL = ssl.create_default_context(cafile=certifi.where())

from data import settings
from data.config import GEMINI_MODEL

logger = logging.getLogger(__name__)

GEMINI_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    f"{GEMINI_MODEL}:generateContent"
)

# ------------------------------------------------------------------
# Lokal ijodiy dvigatel (API'siz ishlaydigan zaxira)
# ------------------------------------------------------------------

THEMES = {
    "gaming": {
        "emoji_uz": "🎮", "label_uz": "Gaming", "label_us": "Gaming", "label_ru": "Gaming",
        "words": ["Shadow", "Reaper", "Slayer", "Hunter", "Sniper", "Blade", "Wolf", "Venom",
                  "Killer", "Phantom", "Legend", "Sniper", "Rider", "Beast", "Rampage", "Overlord"],
    },
    "anime": {
        "emoji_uz": "🥷", "label_uz": "Anime", "label_us": "Anime", "label_ru": "Аниме",
        "words": ["Itachi", "Kakashi", "Zoro", "Levi", "Gojo", "Tanjiro", "Naruto", "Rengoku",
                  "Saitama", "Kirito", "Yato", "Kaneki", "Senju", "Uchiha", "Akatsuki", "Sensei"],
    },
    "sevgi": {
        "emoji_uz": "💖", "label_uz": "Sevgi", "label_us": "Love", "label_ru": "Любовь",
        "words": ["Sweet", "Angel", "Cherry", "Blossom", "Darling", "Lovely", "Sweetie", "Honey",
                  "Rose", "Butterfly", "Melody", "Stardust", "Dreamy", "Cutie", "Sunshine", "Moonlight"],
    },
    "dark": {
        "emoji_uz": "🖤", "label_uz": "Dark", "label_us": "Dark", "label_ru": "Dark",
        "words": ["Demon", "Ghost", "Death", "Nyx", "Raven", "Grim", "Void", "Shadow",
                  "Hollow", "Wraith", "Sinister", "Nocturne", "Abyss", "Cursed", "Eclipse", "Requiem"],
    },
    "premium": {
        "emoji_uz": "👑", "label_uz": "Premium", "label_us": "Premium", "label_ru": "Премиум",
        "words": ["Lord", "King", "Baron", "Emperor", "Royal", "Crown", "Imperial", "Monarch",
                  "Grand", "Duke", "Knight", "Elite", "Supreme", "Ace", "Titan", "Sovereign"],
    },
    "qiziqarli": {
        "emoji_uz": "😂", "label_uz": "Qiziqarli", "label_us": "Funny", "label_ru": "Смешные",
        "words": ["Shalva", "Gapa", "Shoshilo", "Kulcha", "Bossik", "Jigar", "Dosli", "Oripov",
                  "ShumBola", "Koptok", "Chimchik", "Do'pi", "Kelasi", "Poshsha", "Laqqi", "Tuya"],
    },
}

DECO = ["༄", "乂", "亗", "࿐", "☰", "⌁", "♛", "★", "෴", "ش", "™", "乡", "๛", "✗", "⚡", "꧁", "꧂"]
EMOJIS = ["🐺", "🖤", "⚡", "🔥", "💜", "👑", "🥷", "🌙", "✨", "😎", "🍀", "🐉"]

# Short, name-friendly vocabulary for the offline fallback.
LOCAL_WORDS = {
    "uz": {
        "gaming": ["Ace", "Clutch", "Pixel", "Afsona", "Nova", "Rift", "Pro", "GG"],
        "anime": ["Kage", "Hoshi", "Ronin", "Oni", "Sora", "Yoru", "Ruh", "Senpai"],
        "sevgi": ["Yurak", "Oy", "Gul", "Mehr", "Nafis", "Nur", "Muse", "Bloom"],
        "dark": ["Tungi", "Soya", "Void", "Noir", "Haze", "Nyx", "Echo", "Raven"],
        "premium": ["Prime", "Noyob", "Aura", "Rare", "Studio", "Icon", "Elite", "Era"],
        "qiziqarli": ["Jigar", "Shum bola", "Kulcha", "Laqqi", "Do'ppi", "Qiziqchi", "Maza", "Chill"],
    },
    "us": {
        "gaming": ["Ace", "Clutch", "Pixel", "Legend", "Nova", "Rift", "Pro", "GG"],
        "anime": ["Kage", "Hoshi", "Ronin", "Oni", "Sora", "Yoru", "Kitsune", "Senpai"],
        "sevgi": ["Muse", "Bloom", "Honey", "Moon", "Amor", "Darling", "Rose", "Glow"],
        "dark": ["Void", "Noir", "Haze", "Nyx", "Raven", "Echo", "Eclipse", "Ash"],
        "premium": ["Prime", "Rare", "Aura", "Studio", "Archive", "Icon", "Elite", "Era"],
        "qiziqarli": ["Goof", "Giggles", "Noodle", "Oops", "Bloop", "Chaos", "Chill", "Mischief"],
    },
    "ru": {
        "gaming": ["Ace", "Clutch", "Pixel", "Легенда", "Nova", "Rift", "Pro", "GG"],
        "anime": ["Kage", "Hoshi", "Ronin", "Oni", "Sora", "Yoru", "Kitsune", "Senpai"],
        "sevgi": ["Милая", "Луна", "Сердце", "Нежность", "Muse", "Bloom", "Rose", "Glow"],
        "dark": ["Тень", "Ночь", "Void", "Noir", "Haze", "Nyx", "Эхо", "Raven"],
        "premium": ["Prime", "Редкий", "Aura", "Studio", "Icon", "Elite", "Люкс", "Era"],
        "qiziqarli": ["Шутник", "Бублик", "Хаос", "Oops", "Chill", "Кекс", "Смешинка", "Нудл"],
    },
}

TRANSLIT = {
    "a": "a", "b": "b", "c": "c", "d": "d", "e": "e", "f": "f", "g": "g", "h": "h",
    "i": "i", "j": "j", "k": "k", "l": "l", "m": "m", "n": "n", "o": "o", "p": "p",
    "q": "q", "r": "r", "s": "s", "t": "t", "u": "u", "v": "v", "w": "w", "x": "x",
    "y": "y", "z": "z", "'": "", "’": "", "‘": "",
}


def _clean_name(name: str) -> str:
    # Keep the exact case the user typed; styled outputs must respect it.
    return name.strip()[:20]


def _preserve_initial_capital(source: str, nickname: str) -> str:
    first_source = next((ch for ch in source.strip() if ch.isalpha()), "")
    if not first_source or not first_source.isupper():
        return nickname
    for index, ch in enumerate(nickname):
        if ch.isalpha():
            upper = ch.upper()
            if upper == ch:
                upper = first_source.upper()
            return nickname[:index] + upper + nickname[index + 1:]
    return nickname


def _stylize(word: str) -> str:
    """So'zga turli bezaklar qo'shib kayfiyat beradi."""
    variants = [
        word,
        f"꧁{word}꧂",
        f"{random.choice(DECO)}{word}{random.choice(DECO)}",
        f"{word}™",
        f"{word.upper()}",
        f"{word.lower()}",
        f"{word}{random.choice(EMOJIS)}",
        f"{random.choice(EMOJIS)}{word}",
        f"『{word}』",
        f"〖{word}〗",
    ]
    return random.choice(variants)


def generate_local_nicks(name: str, theme_key: str, count: int = 10, language: str = "uz") -> list[str]:
    """Offline fallback: short, distinct, theme-aware ideas built around the name."""
    theme = THEMES.get(theme_key, THEMES["gaming"])
    clean = _clean_name(name)
    words = LOCAL_WORDS.get(language, LOCAL_WORDS["uz"]).get(theme_key, theme["words"])
    # Mix clean social handles with a few decorated display-name styles.
    patterns = [
        lambda n, w: f"{n} · {w}",
        lambda n, w: f"{n}.{w.lower()}",
        lambda n, w: f"{n} × {w}",
        lambda n, w: f"𓆩 {n} 𓆪 {w}",
        lambda n, w: f"『{n}』 {w}",
        lambda n, w: f"{n} / {w}",
        lambda n, w: f"{w} · {n}",
        lambda n, w: f"{n} ᵛⁱᵇᵉ",
    ]
    clean_options = []
    for word in words[:2]:
        compact = word.lower().replace(" ", "").replace(".", "")
        clean_options.extend((f"{clean}.{compact}", f"{clean}{compact}", f"{compact}.{clean}"))
    decorated = [pattern(clean, word) for word in words for pattern in patterns]
    random.shuffle(decorated)
    # Put clean, handle-like ideas first; decorated display names follow.
    candidates = clean_options + decorated
    unique = list(dict.fromkeys(candidates))
    return [_preserve_initial_capital(name, nick) for nick in unique[:count]]


def get_theme_buttons() -> list[tuple]:
    """[(callback_data, label_uz, emoji), ...]"""
    return [
        (f"aigen_{key}", theme["emoji_uz"], theme["label_uz"])
        for key, theme in THEMES.items()
    ]


# ------------------------------------------------------------------
# Gemini AI (haqiqiy ijodiy niklar)
# ------------------------------------------------------------------

async def generate_ai_nicks(name: str, theme_key: str, language: str = "uz", count: int = 10) -> list[str] | None:
    """Gemini orqali ijodiy niklar. Xato/limit bo'lsa None qaytaradi."""
    key = settings.gemini_key()
    if not key:
        return None

    theme = THEMES.get(theme_key, THEMES["gaming"])
    lang_name = {"uz": "uzbek", "us": "english", "ru": "russian"}.get(language, "uzbek")
    prompt = (
        f"Create {count} creative, stylish gaming/social media nicknames based on the "
        f"name '{name}' with a '{theme_key}' vibe. Mix the person's name with creative words, "
        f"use unicode decorations like ꧁ 亗 ༄ 乂 and rare emojis. 1-2 word styles, "
        f"each under 22 characters. Preserve the capitalization of the supplied name; "
        f"if it begins with an uppercase letter, every nickname containing it must too. "
        f"Make each option feel distinct and personal, not like a random symbol template. "
        f"Make the first five options clean, handle-like names using letters and at most one dot. "
        f"Then offer display-name versions with at most one tasteful decoration. Avoid random digits and repeated templates. "
        f"Reply ONLY with the nicknames, one per line, "
        f"no numbers, no explanations. Descriptions must feel natural in {lang_name} culture."
    )

    from data.gemini import ask
    text = await ask(prompt, system="You are a creative nickname designer. Output only nicknames, one per line.",
                     max_tokens=600, temperature=1.0)
    if not text:
        return None
    nicks = [line.strip().lstrip("0123456789.-) ") for line in text.splitlines()]
    nicks = [n for n in nicks if n][:count]
    return [_preserve_initial_capital(name, nick) for nick in nicks] or None


async def generate_nicks(name: str, theme_key: str, language: str = "uz", count: int = 10) -> tuple[list[str], str]:
    """Asosiy kirish nuqtasi: (nicks, source) qaytaradi. source: 'ai' yoki 'local'."""
    nicks = await generate_ai_nicks(name, theme_key, language, count)
    if nicks:
        return nicks, "ai"
    return generate_local_nicks(name, theme_key, count, language), "local"


def format_nicks_list(nicks: list[str], title: str) -> str:
    lines = [f"<b>{html.escape(title)}</b>\n"]
    for i, nick in enumerate(nicks, 1):
        lines.append(f"{i}. <code>{html.escape(nick)}</code>")
    return "\n".join(lines)
