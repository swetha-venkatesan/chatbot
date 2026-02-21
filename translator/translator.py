"""
translator.py
─────────────
Backend logic for the LinguaFlow translator.

Dependencies (install with pip):
    pip install deep-translator langdetect flask

deep-translator uses Google Translate under the hood for free,
reliable translation across 100+ languages.
"""

from deep_translator import GoogleTranslator
from langdetect import detect as lang_detect, LangDetectException


# ── Supported Languages ──────────────────────────────────────────────────────
# Full list of languages supported by deep-translator / Google Translate
SUPPORTED_LANGUAGES = {
    "af": "Afrikaans",     "sq": "Albanian",       "am": "Amharic",
    "ar": "Arabic",        "hy": "Armenian",        "az": "Azerbaijani",
    "eu": "Basque",        "be": "Belarusian",      "bn": "Bengali",
    "bs": "Bosnian",       "bg": "Bulgarian",       "ca": "Catalan",
    "zh-CN": "Chinese (Simplified)", "zh-TW": "Chinese (Traditional)",
    "co": "Corsican",      "hr": "Croatian",        "cs": "Czech",
    "da": "Danish",        "nl": "Dutch",           "en": "English",
    "eo": "Esperanto",     "et": "Estonian",        "fi": "Finnish",
    "fr": "French",        "fy": "Frisian",         "gl": "Galician",
    "ka": "Georgian",      "de": "German",          "el": "Greek",
    "gu": "Gujarati",      "ht": "Haitian Creole",  "ha": "Hausa",
    "he": "Hebrew",        "hi": "Hindi",           "hu": "Hungarian",
    "is": "Icelandic",     "ig": "Igbo",            "id": "Indonesian",
    "ga": "Irish",         "it": "Italian",         "ja": "Japanese",
    "jv": "Javanese",      "kn": "Kannada",         "kk": "Kazakh",
    "km": "Khmer",         "ko": "Korean",          "ku": "Kurdish",
    "ky": "Kyrgyz",        "lo": "Lao",             "la": "Latin",
    "lv": "Latvian",       "lt": "Lithuanian",      "lb": "Luxembourgish",
    "mk": "Macedonian",    "mg": "Malagasy",         "ms": "Malay",
    "ml": "Malayalam",     "mt": "Maltese",          "mi": "Maori",
    "mr": "Marathi",       "mn": "Mongolian",        "my": "Myanmar (Burmese)",
    "ne": "Nepali",        "no": "Norwegian",        "or": "Odia",
    "ps": "Pashto",        "fa": "Persian",          "pl": "Polish",
    "pt": "Portuguese",    "pa": "Punjabi",          "ro": "Romanian",
    "ru": "Russian",       "sm": "Samoan",           "sr": "Serbian",
    "st": "Sesotho",       "sn": "Shona",            "sd": "Sindhi",
    "si": "Sinhala",       "sk": "Slovak",           "sl": "Slovenian",
    "so": "Somali",        "es": "Spanish",          "su": "Sundanese",
    "sw": "Swahili",       "sv": "Swedish",          "tg": "Tajik",
    "ta": "Tamil",         "te": "Telugu",           "th": "Thai",
    "tl": "Filipino",      "tr": "Turkish",          "uk": "Ukrainian",
    "ur": "Urdu",          "uz": "Uzbek",            "vi": "Vietnamese",
    "cy": "Welsh",         "xh": "Xhosa",            "yi": "Yiddish",
    "yo": "Yoruba",        "zu": "Zulu",
}


def get_supported_languages() -> list[dict]:
    """Return sorted list of {code, name} dicts for the frontend."""
    return sorted(
        [{"code": code, "name": name} for code, name in SUPPORTED_LANGUAGES.items()],
        key=lambda x: x["name"]
    )


def detect_language(text: str) -> dict:
    """
    Detect the language of a text snippet.
    Returns {"code": "en", "name": "English"} or {"error": "..."}.
    """
    try:
        code = lang_detect(text)
        # langdetect may return e.g. "zh-cn" — normalise to our keys
        code_norm = code.lower()
        name = SUPPORTED_LANGUAGES.get(code_norm) or SUPPORTED_LANGUAGES.get(code_norm.split("-")[0])
        if not name:
            name = code.upper()
        return {"code": code_norm, "name": name}
    except LangDetectException:
        return {"error": "Could not detect language. Please type more text."}
    except Exception as e:
        return {"error": str(e)}


def translate_text(text: str, source: str = "auto", target: str = "en") -> dict:
    """
    Translate text from source language to target language.

    Args:
        text:   The text to translate.
        source: BCP-47 language code or "auto" for auto-detection.
        target: BCP-47 language code for the output language.

    Returns:
        {
            "translation": "...",
            "source":      "en",
            "source_name": "English",
            "target":      "es",
            "target_name": "Spanish",
            "detected":    True/False,
        }
        or {"error": "..."} on failure.
    """
    try:
        src = "auto" if source == "auto" else source

        translator = GoogleTranslator(source=src, target=target)
        translated = translator.translate(text)

        # Detect source language if auto was used
        detected = source == "auto"
        detected_code = src
        if detected:
            detection = detect_language(text)
            if "code" in detection:
                detected_code = detection["code"]

        source_name = SUPPORTED_LANGUAGES.get(detected_code, detected_code.upper())
        target_name = SUPPORTED_LANGUAGES.get(target, target.upper())

        return {
            "translation": translated,
            "source":      detected_code,
            "source_name": source_name,
            "target":      target,
            "target_name": target_name,
            "detected":    detected,
        }

    except Exception as e:
        return {"error": f"Translation failed: {str(e)}"}