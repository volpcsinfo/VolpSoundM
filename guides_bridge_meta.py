# -*- coding: utf-8 -*-
"""
Metadatos de las 12 nuevas guías SEO puente para VolpSoundM.
Total del sitio tras combinar con las 6 guías existentes: 18 guías × 16 idiomas = 288 artículos.
"""

BRIDGE_DATE = "2026-12-31"

BRIDGE_META = {
    "6000-hz-notch-audio-guide": {
        "utm": "guide_6khz",
        "gum": "gClinical",
        "category": "frequency",
        "freqs": [6000],
        "kindle": False,
        "app_focus": False,
    },
    "5500-hz-notch-sound-guide": {
        "utm": "guide_55khz",
        "gum": "gNotchExt",
        "category": "frequency",
        "freqs": [5500],
        "kindle": False,
        "app_focus": False,
    },
    "7500-hz-notch-sound-guide": {
        "utm": "guide_75khz",
        "gum": "gNotchExt",
        "category": "frequency",
        "freqs": [7500],
        "kindle": False,
        "app_focus": False,
    },
    "4000-hz-vs-8000-hz-pitch-masking": {
        "utm": "guide_4v8khz",
        "gum": "gClinical",
        "category": "frequency",
        "freqs": [4000, 8000],
        "kindle": False,
        "app_focus": False,
    },
    "9000-hz-vs-11000-hz-high-frequency-audio": {
        "utm": "guide_9v11khz",
        "gum": "gHighFreq",
        "category": "frequency",
        "freqs": [9000, 11000],
        "kindle": False,
        "app_focus": False,
    },
    "white-noise-vs-pink-noise-vs-brown-noise": {
        "utm": "guide_noise_colors",
        "gum": "gUltimate",
        "category": "sleep",
        "freqs": [6000, 7500],
        "kindle": True,
        "app_focus": False,
    },
    "rain-sounds-for-sleep-and-focus": {
        "utm": "guide_rain_loops",
        "gum": "gExtAmbient",
        "category": "sleep",
        "freqs": [6000],
        "kindle": False,
        "app_focus": False,
    },
    "10-hour-black-screen-sleep-audio": {
        "utm": "guide_10h_black",
        "gum": "gLong",
        "category": "sleep",
        "freqs": [6500, 8000],
        "kindle": True,
        "app_focus": False,
    },
    "offline-sleep-sound-player-android": {
        "utm": "guide_android_app",
        "gum": "gAllAccess",
        "category": "formats",
        "freqs": [],
        "kindle": True,
        "app_focus": True,
    },
    "looping-wav-files-for-sleep-speakers": {
        "utm": "guide_loop_wav",
        "gum": "gAllAccess",
        "category": "formats",
        "freqs": [],
        "kindle": False,
        "app_focus": False,
    },
    "apple-music-gapless-settings-for-sound-masking": {
        "utm": "guide_apple_settings",
        "gum": "gNotchExt",
        "category": "formats",
        "freqs": [6000, 5500, 7500],
        "kindle": False,
        "app_focus": False,
    },
    "sound-masking-vs-complete-silence-at-night": {
        "utm": "guide_silence_night",
        "gum": "gExtAmbient",
        "category": "sleep",
        "freqs": [6500],
        "kindle": True,
        "app_focus": False,
    },
}

BRIDGE_SLUGS = list(BRIDGE_META.keys())

GUIDE_CATEGORY_MAP = {
    "pink-vs-brown-noise-tinnitus": "sleep",
    "tinnitus-pitch-frequency-at-home": "frequency",
    "notched-noise-tinnitus-relief": "frequency",
    "tinnitus-sleep-sound-therapy": "sleep",
    "tinnitus-masking-volume-guide": "sleep",
    "wav-vs-streaming-tinnitus-sound": "formats",
    **{k: v["category"] for k, v in BRIDGE_META.items()},
}

CAT_LABELS = {
    "en": {"frequency": "Frequency & Notch", "sleep": "Sleep & Night Routine", "formats": "WAV, Streaming & App"},
    "es": {"frequency": "Frecuencias y Notch", "sleep": "Sueño y Rutina Nocturna", "formats": "WAV, Streaming y App"},
    "de": {"frequency": "Frequenzen & Notch", "sleep": "Schlaf & Abendroutine", "formats": "WAV, Streaming & App"},
    "fr": {"frequency": "Fréquences & Notch", "sleep": "Sommeil & Nuit", "formats": "WAV, Streaming & App"},
    "it": {"frequency": "Frequenze & Notch", "sleep": "Sonno & Notte", "formats": "WAV, Streaming & App"},
    "pt": {"frequency": "Frequências & Notch", "sleep": "Sono & Noite", "formats": "WAV, Streaming & App"},
    "ja": {"frequency": "周波数・ノッチ", "sleep": "睡眠・夜間ルーティン", "formats": "WAV・配信・アプリ"},
    "ko": {"frequency": "주파수 & 노치", "sleep": "수면 & 야간 루틴", "formats": "WAV · 스트리밍 · 앱"},
    "ar": {"frequency": "الترددات والفلتر", "sleep": "النوم والروتين الليلي", "formats": "WAV والبث والتطبيق"},
    "tr": {"frequency": "Frekans & Notch", "sleep": "Uyku & Gece Rutini", "formats": "WAV, Yayın & Uygulama"},
    "ru": {"frequency": "Частоты и Notch", "sleep": "Сон и вечерняя рутина", "formats": "WAV, стриминг и приложение"},
    "nl": {"frequency": "Frequenties & Notch", "sleep": "Slaap & Nachtroutine", "formats": "WAV, Streaming & App"},
    "el": {"frequency": "Συχνότητες & Notch", "sleep": "Ύπνος & Νύχτα", "formats": "WAV, Streaming & App"},
    "hi": {"frequency": "फ़्रीक्वेंसी और नॉच", "sleep": "नींद और रात की दिनचर्या", "formats": "WAV, स्ट्रीमिंग और ऐप"},
    "zh": {"frequency": "频段与陷波", "sleep": "睡眠与夜间习惯", "formats": "WAV、流媒体与应用"},
    "sv": {"frequency": "Frekvenser & Notch", "sleep": "Sömn & Kvällsrutin", "formats": "WAV, Streaming & App"},
}
