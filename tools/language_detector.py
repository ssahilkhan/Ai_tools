import sys
import json

try:
    from langdetect import detect, detect_langs, DetectorFactory
    DetectorFactory.seed = 0
    HAS_LANGDETECT = True
except ImportError:
    HAS_LANGDETECT = False


LANGUAGE_NAMES = {
    "af": "Afrikaans", "ar": "Arabic", "bg": "Bulgarian", "bn": "Bengali",
    "ca": "Catalan", "cs": "Czech", "cy": "Welsh", "da": "Danish",
    "de": "German", "el": "Greek", "en": "English", "es": "Spanish",
    "et": "Estonian", "fa": "Persian", "fi": "Finnish", "fr": "French",
    "gu": "Gujarati", "he": "Hebrew", "hi": "Hindi", "hr": "Croatian",
    "hu": "Hungarian", "id": "Indonesian", "it": "Italian", "ja": "Japanese",
    "kn": "Kannada", "ko": "Korean", "lt": "Lithuanian", "lv": "Latvian",
    "mk": "Macedonian", "ml": "Malayalam", "mr": "Marathi", "ne": "Nepali",
    "nl": "Dutch", "no": "Norwegian", "pa": "Punjabi", "pl": "Polish",
    "pt": "Portuguese", "ro": "Romanian", "ru": "Russian", "sk": "Slovak",
    "sl": "Slovenian", "so": "Somali", "sq": "Albanian", "sv": "Swedish",
    "sw": "Swahili", "ta": "Tamil", "te": "Telugu", "th": "Thai",
    "tl": "Tagalog", "tr": "Turkish", "uk": "Ukrainian", "ur": "Urdu",
    "vi": "Vietnamese", "zh-cn": "Chinese (Simplified)", "zh-tw": "Chinese (Traditional)",
}


def detect_language(text):
    if not HAS_LANGDETECT:
        return {"error": "langdetect not installed. Install with: pip install langdetect"}
    lang_code = detect(text)
    lang_name = LANGUAGE_NAMES.get(lang_code, lang_code)
    lang_probs = detect_langs(text)
    probabilities = [
        {"language": LANGUAGE_NAMES.get(str(l.lang), str(l.lang)), "code": str(l.lang), "probability": round(l.prob, 4)}
        for l in sorted(lang_probs, key=lambda x: x.prob, reverse=True)
    ]
    return {
        "text_preview": text[:100] + ("..." if len(text) > 100 else ""),
        "detected_language": lang_name,
        "language_code": lang_code,
        "probabilities": probabilities,
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m tools.language_detector <text>")
        sys.exit(1)
    text = " ".join(sys.argv[1:])
    result = detect_language(text)
    print(json.dumps(result, indent=2))
