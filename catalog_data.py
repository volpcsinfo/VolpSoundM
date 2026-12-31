# -*- coding: utf-8 -*-
"""
Datos verificados del ecosistema VolpSound.
Solo metadatos públicos seguros para clientes (sin vistas, horas reproducidas,
reproducciones exactas, porcentajes internos ni rangos de fechas analíticos).
Todos los enlaces de Apple Music están limpios sin /es/ ni /ar/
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

# Métricas públicas de catálogo y precios (sin datos internos de tráfico ni analítica)
STATS_VERIFIED = {
    "yt_videos_cataloged": 376,
    "bundle_individual_total": 40.00,
    "bundle_price": 19.99,
    "bundle_savings": 20.01,
    "bundle_savings_pct": 50,
    "total_languages": 16,
    "total_guides": 18,
    "total_bands": 17,
    "long_session_hours": 10,
}

# Bandas más populares en Apple Music (ranking y barra relativa — sin conteos brutos ni fechas)
APPLE_TOP_TRACKS = [
    {"hz": 6000,  "label": "6.0 kHz",  "rank": 1, "pct": 100},
    {"hz": 5500,  "label": "5.5 kHz",  "rank": 2, "pct": 63},
    {"hz": 7500,  "label": "7.5 kHz",  "rank": 3, "pct": 28},
    {"hz": 11000, "label": "11.0 kHz", "rank": 4, "pct": 13},
    {"hz": 10000, "label": "10.0 kHz", "rank": 5, "pct": 9},
    {"hz": 8500,  "label": "8.5 kHz",  "rank": 6, "pct": 9},
]

# 17 Singles / EPs de frecuencia pura en Apple Music (2.E.2 — SIN /es/ ni /ar/)
# + videos YT verificados + pack Gumroad sugerido (cero métricas internas expuestas)
FREQUENCIES = [
    {
        "hz": 4000,
        "label": "4.0 kHz",
        "am": "https://music.apple.com/album/tinnitus-4000hz-relief-single-ep/1886014029",
        "gumroad": "oxpgry",
        "yt_es": "https://youtu.be/RPOyA6ziE_Y",
        "yt_es_label": "10h Pantalla Negra · ES",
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
        "yt_es": "https://youtu.be/H8tX8RUlTas",
        "yt_es_label": "30s Test · ES",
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
        "yt_es": "https://youtu.be/fNKg_tEBnUY",
        "yt_es_label": "10h Ruido Rosa + Lluvia · ES",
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
        "yt_es": "https://youtu.be/2FladBc7R0c",
        "yt_es_label": "10h Pantalla Negra · ES",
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
        "yt_es": "https://youtu.be/qSF2lZyeEPI",
        "yt_es_label": "10h Ruido Blanco · ES",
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
        "yt_es": "https://youtu.be/9y2WX_kkeLU",
        "yt_es_label": "30s Test · ES",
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
        "yt_es": "https://youtu.be/lZ7olOaNHhc",
        "yt_es_label": "10h Ruido Blanco · ES",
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
        "yt_es": "https://youtu.be/Efiec1JI2Os",
        "yt_es_label": "30s Test · ES",
        "yt_en": "https://youtu.be/ZziF0ihoY_g",
        "yt_en_label": "10h Black Screen · EN",
        "note": "high_hours",
        "colors": []
    },
    {
        "hz": 9000,
        "label": "9.0 kHz",
        "am": "https://music.apple.com/album/9000-hz-notch-filter-for-tinnitus-relief-single-ep/1887664781",
        "gumroad": "bdhtq",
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
        "yt_es": "https://youtu.be/Nmdq10cD65k",
        "yt_es_label": "10h Pantalla Negra · ES",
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
        "yt_es": "https://youtu.be/KEoY4pMAK-E",
        "yt_es_label": "10h Pantalla Negra · ES",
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
        "yt_es": "https://youtu.be/w7v6m9z5rMI",
        "yt_es_label": "30s Test · ES",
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
        "yt_es": "https://youtu.be/86ZF5pJfj6g",
        "yt_es_label": "10h Pantalla Negra · ES",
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
        "yt_es": "https://youtu.be/bQTjYX_GamE",
        "yt_es_label": "10h High-Pitch · ES",
        "yt_en": "https://youtu.be/4e455Uf6vQ8",
        "yt_en_label": "30s Test · EN",
        "note": "popular_10h",
        "colors": []
    },
]

# Sesiones destacadas de YouTube verificadas (separadas EN / ES, sin horas vistas ni fechas)
YT_FEATURED = {
    "en": [
        {"title": "8.5 kHz Notch Filter · 10 Hours Black Screen", "url": "https://youtu.be/ZziF0ihoY_g", "meta": "10 h · Black screen · Continuous loop"},
        {"title": "9.0 kHz Notch Pink Noise · 1 Hour Neon Aura", "url": "https://youtu.be/1asSXZk6JPQ", "meta": "1 h · Pink noise · Ambient loop"},
        {"title": "11.0 kHz Notch Pink Noise · 1 Hour Sleep & Masking", "url": "https://youtu.be/SOAJwP0FIAo", "meta": "1 h · High-frequency masking"},
        {"title": "7.5 kHz Notch Pink Noise · 1 Hour Night Stars", "url": "https://youtu.be/DTFEZjMFfsI", "meta": "1 h · Soft night ambience"},
    ],
    "es": [
        {"title": "6.5 kHz Ruido Blanco con Filtro Notch · 10 Horas", "url": "https://youtu.be/2FladBc7R0c", "meta": "10 h · Pantalla negra · Sin interrupciones"},
        {"title": "8.0 kHz Ruido Blanco con Filtro Notch · 10 Horas", "url": "https://youtu.be/lZ7olOaNHhc", "meta": "10 h · Pantalla negra · Ruido blanco"},
        {"title": "4.0 kHz Pantalla Negra · 10 Horas", "url": "https://youtu.be/RPOyA6ziE_Y", "meta": "10 h · Sesión nocturna continua"},
        {"title": "6.0 kHz Filtro Notch + Ruido Rosa y Lluvia · 10 Horas", "url": "https://youtu.be/fNKg_tEBnUY", "meta": "10 h · Lluvia suave + ruido rosa"},
    ],
}
