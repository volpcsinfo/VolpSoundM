# -*- coding: utf-8 -*-
"""
Datos verificados del ecosistema VolpSound (fuente: Memoria Maestra 29-dic-2026).
Cero datos inventados. Todos los enlaces de Apple Music están limpios sin /es/ ni /ar/
y apuntan únicamente a singles/EPs (2.E.2) o canciones individuales Color+Hz (2.E.3).
NUNCA se enlazan los 4 álbumes completos de colores (2.E.1).
"""

SITE_BASE = "https://volpcsinfo.github.io/VolpSoundM"
UTILS_BASE = "https://volpcsinfo.github.io/utilsvolpsound"
HUB_BASE = "https://volpcsinfo.github.io/volpsound-hub"
GUIA_BRIDGE = "https://volpcsinfo.github.io/volpsound-guia"
SUPPORT_EMAIL = "volpcsinfo@gmail.com"
KINDLE_ASIN = "B0HYJBZD2R"
KINDLE_URL = "https://www.amazon.com/dp/B0HYJBZD2R"
LASTMOD = "2026-12-31"

# Estadísticas públicas seguras para clientes (sin ingresos internos, RPM ni CTR)
STATS_VERIFIED = {
    "yt_period": "2026-09-24 – 2026-12-22",
    "yt_videos_cataloged": 376,
    "yt_views_90d": 23187,
    "yt_hours_90d": 796.8,
    "yt_hours_share_8h_plus": 73,
    "am_period": "2026-03 – 2026-11",
    "bundle_individual_total": 40.00,
    "bundle_price": 19.99,
    "bundle_savings": 20.01,
    "bundle_savings_pct": 50,
    "total_languages": 16,
    "total_guides": 18,
}

# Frecuencias más escuchadas en Apple Music (Mar–Nov 2026, solo reproducciones — sin montos de regalías)
APPLE_TOP_TRACKS = [
    {"hz": 6000, "label": "6.0 kHz", "streams": 1647, "pct": 100},
    {"hz": 5500, "label": "5.5 kHz", "streams": 1036, "pct": 63},
    {"hz": 7500, "label": "7.5 kHz", "streams": 465,  "pct": 28},
    {"hz": 11000, "label": "11.0 kHz", "streams": 207, "pct": 13},
    {"hz": 10000, "label": "10.0 kHz", "streams": 147, "pct": 9},
    {"hz": 8500, "label": "8.5 kHz", "streams": 142,  "pct": 9},
]

# 17 Singles / EPs de frecuencia pura en Apple Music (2.E.2 — SIN /es/ ni /ar/)
# + estadísticas reales YT (90d) y AM (CSV) cuando constan + video YT verificado + pack Gumroad sugerido
FREQUENCIES = [
    {
        "hz": 4000,
        "label": "4.0 kHz",
        "am": "https://music.apple.com/album/tinnitus-4000hz-relief-single-ep/1886014029",
        "gumroad": "oxpgry",
        "yt_views": 807,
        "yt_hours": 83.6,
        "am_streams": None,
        "yt_es": "https://youtu.be/RPOyA6ziE_Y",
        "yt_es_label": "10h Pantalla Negra · 64.7 h reproducidas",
        "yt_en": "https://youtu.be/XubrEUGBRnI",
        "yt_en_label": "30s Test · EN",
        "note": "popular_10h",
        "colors": []
    },
    {
        "hz": 4500,
        "label": "4.5 kHz",
        "am": "https://music.apple.com/album/4500-hz-notch-filter-for-tinnitus-relief-single-ep/1891138871",
        "gumroad": "oxpgry",
        "yt_views": 73,
        "yt_hours": 3.1,
        "am_streams": None,
        "yt_es": "https://youtu.be/YlpP8wr8dg4",
        "yt_es_label": "10h Black Screen · ES",
        "yt_en": "https://youtu.be/1GeylsJpFrU",
        "yt_en_label": "10m Track · EN",
        "note": None,
        "colors": []
    },
    {
        "hz": 5000,
        "label": "5.0 kHz",
        "am": "https://music.apple.com/album/5khz-notch-filter-for-tinnitus-relief-ep/6808578446",
        "gumroad": "oxpgry",
        "yt_views": 55,
        "yt_hours": 6.3,
        "am_streams": None,
        "yt_es": "https://youtu.be/sR960xFN7gM",
        "yt_es_label": "10h Black Screen · ES",
        "yt_en": "https://youtu.be/AoButWfIk2A",
        "yt_en_label": "10m Track · EN",
        "note": None,
        "colors": []
    },
    {
        "hz": 5500,
        "label": "5.5 kHz",
        "am": "https://music.apple.com/album/5500-hz-notch-filter-for-tinnitus-relief-single-ep/1890675300",
        "gumroad": "oxpgry",
        "yt_views": 1200,
        "yt_hours": 6.2,
        "am_streams": 1036,
        "yt_es": "https://youtu.be/H8tX8RUlTas",
        "yt_es_label": "30s Test · 757 views",
        "yt_en": "https://youtu.be/fKZa57iTRqs",
        "yt_en_label": "30s Test · EN",
        "note": "top_am_2",
        "colors": []
    },
    {
        "hz": 6000,
        "label": "6.0 kHz",
        "am": "https://music.apple.com/album/6000-hz-notch-filter-for-tinnitus-relief-single-ep/1886457956",
        "gumroad": "bdhtq",
        "yt_views": 2487,
        "yt_hours": 89.7,
        "am_streams": 1647,
        "yt_es": "https://youtu.be/fNKg_tEBnUY",
        "yt_es_label": "10h Pink + Rain · 53.2 h",
        "yt_en": "https://youtu.be/yQq0MOXpGSE",
        "yt_en_label": "10h Black Screen · EN",
        "note": "top_am_1",
        "colors": [
            ("Pink",   "https://music.apple.com/song/pink-6khz-tinnitus-relief/6821670972"),
            ("Silver", "https://music.apple.com/song/silver-6khz-tinnitus-relief/6821670974"),
            ("Blue",   "https://music.apple.com/song/blue-6khz-tinnitus-relief/6821670976"),
            ("Green",  "https://music.apple.com/song/green-6khz-tinnitus-relief/6821670977"),
            ("White",  "https://music.apple.com/song/white-6khz-tinnitus-relief/6821670978"),
            ("Violet", "https://music.apple.com/song/violet-6khz-tinnitus-relief/6821670979"),
            ("Brown",  "https://music.apple.com/song/brown-6khz-tinnitus-relief/6821670980"),
        ]
    },
    {
        "hz": 6500,
        "label": "6.5 kHz",
        "am": "https://music.apple.com/album/6500-hz-notch-filter-for-tinnitus-relief-single-ep/1890554903",
        "gumroad": "bdhtq",
        "yt_views": 8151,
        "yt_hours": 191.9,
        "am_streams": None,
        "yt_es": "https://youtu.be/2FladBc7R0c",
        "yt_es_label": "10h Black Screen · 59.5 h",
        "yt_en": "https://youtu.be/O0Ga5WqG-Ys",
        "yt_en_label": "10m Track · EN",
        "note": "top_yt_1",
        "colors": []
    },
    {
        "hz": 7000,
        "label": "7.0 kHz",
        "am": "https://music.apple.com/album/7000-hz-notch-filter-for-tinnitus-relief-single-ep/1887705955",
        "gumroad": "bdhtq",
        "yt_views": 356,
        "yt_hours": 7.1,
        "am_streams": None,
        "yt_es": "https://youtu.be/qSF2lZyeEPI",
        "yt_es_label": "10h White · ES",
        "yt_en": "https://youtu.be/UBiTqvQwo0A",
        "yt_en_label": "10m Track · EN",
        "note": None,
        "colors": []
    },
    {
        "hz": 7500,
        "label": "7.5 kHz",
        "am": "https://music.apple.com/album/7500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542212",
        "gumroad": "oxpgry",
        "yt_views": 1633,
        "yt_hours": 8.9,
        "am_streams": 465,
        "yt_es": "https://youtu.be/9y2WX_kkeLU",
        "yt_es_label": "30s Test · 552 views",
        "yt_en": "https://youtu.be/DTFEZjMFfsI",
        "yt_en_label": "1h Pink Night Stars · EN",
        "note": "top_am_3",
        "colors": [
            ("Pink",   "https://music.apple.com/song/pink-7-5-khz-tinnitus-relief/6820564886"),
            ("Blue",   "https://music.apple.com/song/blue-7-5-khz-tinnitus-relief/6820564888"),
            ("White",  "https://music.apple.com/song/white-7-5-khz-tinnitus-relief/6820564889"),
            ("Green",  "https://music.apple.com/song/green-7-5-khz-tinnitus-relief/6820564890"),
            ("Brown",  "https://music.apple.com/song/brown-7-5-khz-tinnitus-relief/6820564891"),
            ("Silver", "https://music.apple.com/song/silver-7-5-khz-tinnitus-relief/6820564892"),
            ("Violet", "https://music.apple.com/song/violet-7-5-khz-tinnitus-relief/6820564893"),
        ]
    },
    {
        "hz": 8000,
        "label": "8.0 kHz",
        "am": "https://music.apple.com/album/8000-hz-notch-filter-for-tinnitus-relief-single-ep/6818900453",
        "gumroad": "bdhtq",
        "yt_views": 1180,
        "yt_hours": 128.3,
        "am_streams": None,
        "yt_es": "https://youtu.be/lZ7olOaNHhc",
        "yt_es_label": "10h White · 89.8 h",
        "yt_en": "https://youtu.be/ZYfEfpgl48Y",
        "yt_en_label": "10h Black Screen · EN",
        "note": "high_hours",
        "colors": []
    },
    {
        "hz": 8500,
        "label": "8.5 kHz",
        "am": "https://music.apple.com/album/8500-hz-notch-filter-for-tinnitus-relief-single-ep/1890542651",
        "gumroad": "oxpgry",
        "yt_views": 591,
        "yt_hours": 77.7,
        "am_streams": 142,
        "yt_es": "https://youtu.be/Efiec1JI2Os",
        "yt_es_label": "30s Test · ES",
        "yt_en": "https://youtu.be/ZziF0ihoY_g",
        "yt_en_label": "10h Black Screen · 75.8 h",
        "note": "high_hours",
        "colors": []
    },
    {
        "hz": 9000,
        "label": "9.0 kHz",
        "am": "https://music.apple.com/album/9000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664781",
        "gumroad": "bdhtq",
        "yt_views": 988,
        "yt_hours": 6.7,
        "am_streams": None,
        "yt_es": "https://youtu.be/TXix4Bc8Lzo",
        "yt_es_label": "30s Pink Preview · ES",
        "yt_en": "https://youtu.be/1asSXZk6JPQ",
        "yt_en_label": "1h Pink Neon Aura · EN",
        "note": None,
        "colors": [
            ("Pink",   "https://music.apple.com/song/pink-9khz-tinnitus-filter/6818432873"),
            ("Blue",   "https://music.apple.com/song/blue-9khz-tinnitus-filter/6818432874"),
            ("White",  "https://music.apple.com/song/white-9khz-tinnitus-filter/6818432875"),
            ("Green",  "https://music.apple.com/song/green-9khz-tinnitus-filter/6818432876"),
            ("Brown",  "https://music.apple.com/song/brown-9khz-tinnitus-filter/6818432877"),
            ("Silver", "https://music.apple.com/song/silver-9khz-tinnitus-filter/6818432878"),
            ("Violet", "https://music.apple.com/song/violet-9khz-tinnitus-filter/6818432879"),
        ]
    },
    {
        "hz": 9500,
        "label": "9.5 kHz",
        "am": "https://music.apple.com/album/9500-hz-notch-filter-for-tinnitus-relief-single-ep/1890420447",
        "gumroad": "oxpgry",
        "yt_views": 97,
        "yt_hours": 6.4,
        "am_streams": None,
        "yt_es": "https://youtu.be/44C9qnQCSC8",
        "yt_es_label": "10h Pure White · ES",
        "yt_en": "https://youtu.be/KcZjP0L0qZM",
        "yt_en_label": "10m Track · EN",
        "note": None,
        "colors": []
    },
    {
        "hz": 10000,
        "label": "10.0 kHz",
        "am": "https://music.apple.com/album/10000-hz-notch-filter-for-tinnitus-relief-single-ep/1886691324",
        "gumroad": "bdhtq",
        "yt_views": 693,
        "yt_hours": 7.3,
        "am_streams": 147,
        "yt_es": "https://youtu.be/Nmdq10cD65k",
        "yt_es_label": "10h Black Screen · ES",
        "yt_en": "https://youtu.be/dAaSrwTHEd0",
        "yt_en_label": "10m Track · EN",
        "note": None,
        "colors": []
    },
    {
        "hz": 10500,
        "label": "10.5 kHz",
        "am": "https://music.apple.com/album/10500-hz-notch-filter-for-tinnitus-relief-single-ep/1890554942",
        "gumroad": "oxpgry",
        "yt_views": 58,
        "yt_hours": 18.3,
        "am_streams": None,
        "yt_es": "https://youtu.be/KEoY4pMAK-E",
        "yt_es_label": "10h Black Screen · 16.4 h",
        "yt_en": "https://youtu.be/QJSVHIVD24I",
        "yt_en_label": "10m Track · EN",
        "note": None,
        "colors": []
    },
    {
        "hz": 11000,
        "label": "11.0 kHz",
        "am": "https://music.apple.com/album/11000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664843",
        "gumroad": "bdhtq",
        "yt_views": 660,
        "yt_hours": 4.5,
        "am_streams": 207,
        "yt_es": "https://youtu.be/w7v6m9z5rMI",
        "yt_es_label": "30s Test · 294 views",
        "yt_en": "https://youtu.be/SOAJwP0FIAo",
        "yt_en_label": "1h Pink Noise · EN",
        "note": None,
        "colors": [
            ("Pink",   "https://music.apple.com/song/pink-11khz-tinnitus-relief/6823350322"),
            ("Blue",   "https://music.apple.com/song/blue-11khz-tinnitus-relief/6823350324"),
            ("White",  "https://music.apple.com/song/white-11khz-tinnitus-relief/6823350325"),
            ("Brown",  "https://music.apple.com/song/brown-11khz-tinnitus-relief/6823350326"),
            ("Green",  "https://music.apple.com/song/green-11khz-tinnitus-relief/6823350328"),
            ("Silver", "https://music.apple.com/song/silver-11khz-tinnitus-relief/6823350329"),
            ("Violet", "https://music.apple.com/song/violet-11khz-tinnitus-relief/6823350330"),
        ]
    },
    {
        "hz": 11500,
        "label": "11.5 kHz",
        "am": "https://music.apple.com/album/11500-hz-notch-filter-for-tinnitus-relief-single-ep/1890690850",
        "gumroad": "flkeeh",
        "yt_views": 79,
        "yt_hours": 1.8,
        "am_streams": None,
        "yt_es": "https://youtu.be/86ZF5pJfj6g",
        "yt_es_label": "10h Black Screen · ES",
        "yt_en": "https://youtu.be/UV8UKdcJP8I",
        "yt_en_label": "10m Track · EN",
        "note": None,
        "colors": []
    },
    {
        "hz": 12000,
        "label": "12.0 kHz",
        "am": "https://music.apple.com/album/12000-hz-notch-filter-for-tinnitus-relief-single-ep/1886691218",
        "gumroad": "flkeeh",
        "yt_views": 1534,
        "yt_hours": 60.6,
        "am_streams": None,
        "yt_es": "https://youtu.be/bQTjYX_GamE",
        "yt_es_label": "10h High-Pitch · ES",
        "yt_en": "https://youtu.be/4e455Uf6vQ8",
        "yt_en_label": "30s Test · EN",
        "note": "popular_10h",
        "colors": []
    },
]

# Sesiones destacadas de YouTube verificadas (separadas EN / ES, sin CTR interno)
YT_FEATURED = {
    "en": [
        {"title": "8.5 kHz Notch Filter · 10 Hours Black Screen", "url": "https://youtu.be/ZziF0ihoY_g", "meta": "10 h · 75.8 h watch time · Black screen"},
        {"title": "9.0 kHz Notch Pink Noise · 1 Hour Neon Aura", "url": "https://youtu.be/1asSXZk6JPQ", "meta": "1 h · Pink noise · Dec 2026"},
        {"title": "11.0 kHz Notch Pink Noise · 1 Hour Sleep & Masking", "url": "https://youtu.be/SOAJwP0FIAo", "meta": "1 h · High-frequency masking · Dec 2026"},
        {"title": "7.5 kHz Notch Pink Noise · 1 Hour Night Stars", "url": "https://youtu.be/DTFEZjMFfsI", "meta": "1 h · Night ambience · Dec 2026"},
    ],
    "es": [
        {"title": "6.5 kHz Ruido Blanco con Filtro Notch · 10 Horas", "url": "https://youtu.be/2FladBc7R0c", "meta": "10 h · 59.5 h reproducidas · Pantalla negra"},
        {"title": "8.0 kHz Ruido Blanco con Filtro Notch · 10 Horas", "url": "https://youtu.be/lZ7olOaNHhc", "meta": "10 h · 89.8 h reproducidas · Pantalla negra"},
        {"title": "4.0 kHz Pantalla Negra · 10 Horas", "url": "https://youtu.be/RPOyA6ziE_Y", "meta": "10 h · 64.7 h reproducidas · Sesión nocturna"},
        {"title": "6.0 kHz Filtro Notch + Ruido Rosa y Lluvia · 10 Horas", "url": "https://youtu.be/fNKg_tEBnUY", "meta": "10 h · 53.2 h reproducidas · Lluvia suave"},
    ],
}
