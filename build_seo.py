# -*- coding: utf-8 -*-
"""
Generador estático de VolpSoundM (100 % HTML, CSS y JS puros, sin npm, listo para GitHub Pages).
Ejecuta: python3 build_seo.py
Regenera las 16 páginas principales, las 96 guías SEO (6 × 16 idiomas) y sitemap.xml con <lastmod>.
"""

import os
import json
import html

from catalog_data import (
    SITE_BASE, UTILS_BASE, HUB_BASE, GUIA_BRIDGE, SUPPORT_EMAIL,
    KINDLE_ASIN, KINDLE_URL, LASTMOD,
    STATS_VERIFIED, APPLE_TOP_TRACKS, FREQUENCIES, YT_FEATURED,
)
ASSET_VER = "2026.12.31.2"
from products_data import PRODUCTS, PRODUCT_SLUG, DESC, FREE_TAG
from i18n_ui import UI_I18N
from guides_content import (
    GUIDE_LANGS, GUIDE_DATE, GUIDE_META, GUIDE_SLUGS,
    UI as GUIDE_UI, A as GUIDES,
)
from guides_bridge_meta import BRIDGE_DATE, BRIDGE_META, BRIDGE_SLUGS, GUIDE_CATEGORY_MAP, CAT_LABELS
from guides_bridge_part1 import BRIDGE_PART1
from guides_bridge_part2 import BRIDGE_PART2
from guides_bridge_part3 import BRIDGE_PART3
from guides_bridge_part4 import BRIDGE_PART4

# Fusionar las 6 guías existentes + las 12 nuevas guías puente = 18 guías × 16 idiomas
HOME_FEATURED_SLUGS = list(GUIDE_SLUGS)
for _slug, _m in BRIDGE_META.items():
    GUIDE_META[_slug] = _m
for _part in (BRIDGE_PART1, BRIDGE_PART2, BRIDGE_PART3, BRIDGE_PART4):
    for _lc, _articles in _part.items():
        GUIDES[_lc].update(_articles)
ALL_GUIDE_SLUGS = HOME_FEATURED_SLUGS + BRIDGE_SLUGS
FREQ_MAP = {f["hz"]: f for f in FREQUENCIES}

OG_LOCALES = {
    "en": "en_US", "es": "es_ES", "de": "de_DE", "fr": "fr_FR",
    "it": "it_IT", "pt": "pt_BR", "ja": "ja_JP", "ko": "ko_KR",
    "ar": "ar_AR", "tr": "tr_TR", "ru": "ru_RU", "nl": "nl_NL",
    "el": "el_GR", "hi": "hi_IN", "zh": "zh_CN", "sv": "sv_SE",
}

APP_SAFE_DISC = {
    "en": "VolpSound provides functional audio for focus, relaxation, and restful nights. It is not a medical device and does not replace professional care. Keep volume low and comfortable.",
    "es": "VolpSound ofrece audio funcional para enfoque, relajación y noches tranquilas. No es un dispositivo médico ni sustituye la atención profesional. Mantén el volumen bajo y cómodo.",
    "de": "VolpSound bietet funktionales Audio für Fokus, Entspannung und ruhige Nächte. Kein Medizinprodukt und kein Ersatz für professionelle Betreuung. Lautstärke niedrig halten.",
    "fr": "VolpSound propose un audio fonctionnel pour la concentration, la détente et des nuits calmes. Ce n'est pas un dispositif médical. Gardez un volume bas.",
    "it": "VolpSound offre audio funzionale per concentrazione, relax e notti tranquille. Non è un dispositivo medico. Tieni il volume basso.",
    "pt": "O VolpSound oferece áudio funcional para foco, relaxamento e noites tranquilas. Não é um dispositivo médico. Mantenha o volume baixo.",
    "ja": "VolpSoundは集中・リラックス・静かな夜のための機能性オーディオです。医療機器ではありません。音量は小さめにしてください。",
    "ko": "VolpSound는 집중, 휴식, 평온한 밤을 위한 기능성 오디오입니다. 의료기기가 아닙니다. 볼륨은 낮게 유지하세요.",
    "ar": "يوفر VolpSound صوتًا وظيفيًا للتركيز والاسترخاء وليالٍ هادئة. ليس جهازًا طبيًا. أبقِ مستوى الصوت منخفضًا.",
    "tr": "VolpSound odaklanma, rahatlama ve sakin geceler için işlevsel ses sunar. Tıbbi cihaz değildir. Ses seviyesini düşük tutun.",
    "ru": "VolpSound предоставляет функциональное аудио для фокуса, расслабления и спокойных ночей. Не является медицинским устройством. Держите громкость низкой.",
    "nl": "VolpSound biedt functionele audio voor focus, ontspanning en rustige nachten. Geen medisch hulpmiddel. Houd het volume laag.",
    "el": "Το VolpSound παρέχει λειτουργικό ήχο για συγκέντρωση, χαλάρωση και ήρεμες νύχτες. Δεν είναι ιατρική συσκευή. Κρατήστε χαμηλή την ένταση.",
    "hi": "VolpSound फ़ोकस, आराम और शांत रातों के लिए फ़ंक्शनल ऑडियो देता है। यह चिकित्सा उपकरण नहीं है। आवाज़ कम रखें।",
    "zh": "VolpSound 提供用于专注、放松与宁静夜晚的功能性音频。它不是医疗器械。请将音量调低。",
    "sv": "VolpSound erbjuder funktionellt ljud för fokus, avslappning och lugna nätter. Inte en medicinteknisk produkt. Håll volymen låg.",
}

LANGS = [
    ("en", "English",    ""),
    ("es", "Español",    "es/"),
    ("de", "Deutsch",    "de/"),
    ("fr", "Français",   "fr/"),
    ("it", "Italiano",   "it/"),
    ("pt", "Português",  "pt/"),
    ("ja", "日本語",      "ja/"),
    ("ko", "한국어",      "ko/"),
    ("ar", "العربية",    "ar/"),
    ("tr", "Türkçe",     "tr/"),
    ("ru", "Русский",    "ru/"),
    ("nl", "Nederlands", "nl/"),
    ("el", "Ελληνικά",   "el/"),
    ("hi", "हिन्दी",      "hi/"),
    ("zh", "简体中文",    "zh/"),
    ("sv", "Svenska",    "sv/"),
]

# URLs oficiales limpias (Apple Music sin /es/ ni /ar/, Spotify sin /intl-es/)
URLS = {
    "youtubeSub":   "https://youtube.com/@volpsound?sub_confirmation=1",
    "app":          "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp",
    "gumroadStore": "https://volpsound.gumroad.com",
    "spotify":      "https://open.spotify.com/artist/13FTmj2I6k1Cp0mE8f2nvO",
    "apple":        "https://music.apple.com/artist/volpsound/1885946987",
    "gFree":        PRODUCTS["Free"][0],
    "gAllAccess":   PRODUCTS["AllAccess"][0],
    "gNotchExt":    PRODUCTS["NotchExt"][0],
    "gHighFreq":    PRODUCTS["HighFreq"][0],
    "gExtAmbient":  PRODUCTS["ExtAmbient"][0],
    "gClinical":    PRODUCTS["Clinical"][0],
    "gLong":        PRODUCTS["Long"][0],
    "gUltimate":    PRODUCTS["Ultimate"][0],
}

# Aviso legal obligatorio (16 idiomas)
DISC = {
    "ar": "صوت وظيفي للاسترخاء والتركيز وحجب الأصوات. ليس جهازًا طبيًا ولا يغني عن الرعاية المتخصصة. أبقِ مستوى الصوت منخفضًا.",
    "de": "Funktionales Audio für Entspannung, Fokus und Klangmaskierung. Kein Medizinprodukt und kein Ersatz für professionelle Betreuung. Lautstärke niedrig halten.",
    "el": "Λειτουργικός ήχος για χαλάρωση, συγκέντρωση και συγκάλυψη ήχων. Δεν είναι ιατρική συσκευή και δεν αντικαθιστά την επαγγελματική φροντίδα. Κρατήστε χαμηλή την ένταση.",
    "en": "Functional audio for relaxation, focus, and sound masking. Not a medical device; it does not replace professional care. Keep volume low and comfortable.",
    "es": "Audio funcional para relajación, enfoque y enmascaramiento sonoro. No es un dispositivo médico ni sustituye la atención profesional. Mantén el volumen bajo y cómodo.",
    "fr": "Audio fonctionnel pour la détente, la concentration et le masquage sonore. Ce n'est pas un dispositif médical et ne remplace pas un suivi professionnel. Gardez un volume bas.",
    "hi": "आराम, फ़ोकस और साउंड मास्किंग के लिए फ़ंक्शनल ऑडियो। यह चिकित्सा उपकरण नहीं है और पेशेवर देखभाल का विकल्प नहीं है। आवाज़ कम रखें।",
    "it": "Audio funzionale per rilassamento, concentrazione e mascheramento sonoro. Non è un dispositivo medico e non sostituisce l'assistenza professionale. Tieni il volume basso.",
    "ja": "リラックス・集中・サウンドマスキングのための機能性オーディオです。医療機器ではなく、専門的なケアの代わりにはなりません。音量は小さめにしてください。",
    "ko": "휴식, 집중, 사운드 마스킹을 위한 기능성 오디오입니다. 의료기기가 아니며 전문적인 진료를 대체하지 않습니다. 볼륨은 낮게 유지하세요.",
    "nl": "Functionele audio voor ontspanning, focus en geluidsmaskering. Geen medisch hulpmiddel en geen vervanging voor professionele zorg. Houd het volume laag.",
    "pt": "Áudio funcional para relaxamento, foco e mascaramento sonoro. Não é um dispositivo médico nem substitui acompanhamento profissional. Mantenha o volume baixo.",
    "ru": "Функциональное аудио для расслабления, концентрации и звукового маскирования. Это не медицинское устройство и не заменяет профессиональную помощь. Держите громкость низкой.",
    "sv": "Funktionellt ljud för avslappning, fokus och ljudmaskering. Inte en medicinteknisk produkt och ersätter inte professionell vård. Håll volymen låg.",
    "tr": "Rahatlama, odaklanma ve ses maskeleme için işlevsel ses. Tıbbi cihaz değildir ve profesyonel bakımın yerini tutmaz. Ses seviyesini düşük tutun.",
    "zh": "用于放松、专注和声音遮蔽的功能性音频。它不是医疗器械，也不能替代专业诊疗。请将音量调低。",
}

FREE_LABEL = {
    "ar": "حزمة عيّنة WAV مجانية (Gumroad)", "de": "Kostenloses WAV-Starterpaket (Gumroad)",
    "el": "Δωρεάν πακέτο WAV (Gumroad)", "en": "Free WAV starter pack (Gumroad)",
    "es": "Pack de muestra WAV gratis (Gumroad)", "fr": "Pack d'essai WAV gratuit (Gumroad)",
    "hi": "मुफ़्त WAV सैंपल पैक (Gumroad)", "it": "Pack di prova WAV gratuito (Gumroad)",
    "ja": "無料WAVサンプルパック（Gumroad）", "ko": "무료 WAV 샘플 팩 (Gumroad)",
    "nl": "Gratis WAV-proefpakket (Gumroad)", "pt": "Pack de amostra WAV grátis (Gumroad)",
    "ru": "Бесплатный WAV-пакет (Gumroad)", "sv": "Gratis WAV-provpaket (Gumroad)",
    "tr": "Ücretsiz WAV örnek paketi (Gumroad)", "zh": "免费WAV试用包（Gumroad）",
}

SCRIPT_FONT_MAP = {
    "ja": "&family=Noto+Sans+JP:wght@400;500;700",
    "ko": "&family=Noto+Sans+KR:wght@400;500;700",
    "zh": "&family=Noto+Sans+SC:wght@400;500;700",
    "ar": "&family=Noto+Sans+Arabic:wght@400;500;700",
    "hi": "&family=Noto+Sans+Devanagari:wght@400;500;700",
}

AUTO_LANG_SCRIPT = """<script>
(function () {
  try {
    var supported = %s;
    if (/bot|crawl|spider|slurp|lighthouse|facebookexternalhit|preview/i.test(navigator.userAgent)) return;
    var target = null, saved = null;
    try { saved = localStorage.getItem("volpsound_lang"); } catch (e) {}
    if (saved) {
      if (saved === "en" || supported.indexOf(saved) === -1) return;
      target = saved;
    } else {
      var prefs = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || "en"];
      for (var i = 0; i < prefs.length; i++) {
        var code = String(prefs[i]).toLowerCase().split("-")[0];
        if (code === "en") return;
        if (supported.indexOf(code) !== -1) { target = code; break; }
      }
    }
    if (target) {
      window.location.replace(target + "/" + window.location.search + window.location.hash);
    }
  } catch (e) {}
})();
</script>"""

THEME_INIT_SCRIPT = """<script>(function(){try{if(localStorage.getItem("volpsound_theme")==="light")document.documentElement.setAttribute("data-theme","light");}catch(e){}})();</script>"""

e = html.escape


def lang_subpath(code):
    return next(sp for c, _, sp in LANGS if c == code)


def utm(url, source, medium, campaign):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source={source}&utm_medium={medium}&utm_campaign={campaign}"


def gum_utm(url, lang_code, medium="home"):
    slug = url.rstrip("/").split("/")[-1] if "/l/" in url else "store"
    base = url if "/l/" in url else url.rstrip("/") + "/"
    return utm(base, "volpsoundm", medium, f"{slug}_{lang_code}")


def play_utm(lang_code, medium="home"):
    ref = f"utm_source%3Dvolpsoundm%26utm_medium%3D{medium}%26utm_campaign%3Dapp_{lang_code}"
    return f"{URLS['app']}&referrer={ref}"


def utils_url(lang_code):
    sub = "es/" if lang_code == "es" else ""
    return utm(f"{UTILS_BASE}/{sub}", "volpsoundm", "ecosystem", f"utils_{lang_code}")


def hub_url(lang_code, page="gumroad"):
    sub = lang_subpath(lang_code)
    return utm(f"{HUB_BASE}/{sub}{page}/", "volpsoundm", "ecosystem", f"hub_{lang_code}")


def guia_url(lang_code):
    return utm(GUIA_BRIDGE, "volpsoundm", "kindle", f"guia_{lang_code}")


def font_link(lang_code):
    extra = SCRIPT_FONT_MAP.get(lang_code, "")
    return (
        f'<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        f'    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        f'    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700'
        f'&family=JetBrains+Mono:wght@400;500;600&family=Manrope:wght@600;700;800{extra}&display=swap" rel="stylesheet">'
    )


def hreflang_home():
    lines = [f'    <link rel="alternate" hreflang="{c}" href="{SITE_BASE}/{sp}">' for c, _, sp in LANGS]
    lines.append(f'    <link rel="alternate" hreflang="x-default" href="{SITE_BASE}/">')
    return "\n".join(lines)


def render_header(lang_code, prefix, nav_labels, cta_label, theme_label, is_guide=False):
    home_href = f"{prefix}{lang_subpath(lang_code)}" if is_guide else "./"
    anchor_prefix = f"{prefix}{lang_subpath(lang_code)}" if is_guide else ""
    targets = ["#packs", "#frequencies", "#app", "#stream", "#guides"]
    if lang_code == "es":
        nav_labels = [nav_labels[2], nav_labels[1], nav_labels[0], nav_labels[3], nav_labels[4]]
        targets = ["#app", "#frequencies", "#packs", "#stream", "#guides"]

    nav_links_html = "\n                ".join(
        f'<a href="{anchor_prefix}{href}">{e(lbl)}</a>' for lbl, href in zip(nav_labels, targets)
    )
    drawer_links_html = "\n            ".join(
        f'<a href="{anchor_prefix}{href}">{e(lbl)}</a>' for lbl, href in zip(nav_labels, targets)
    )

    options_html = []
    for c, label, sp in LANGS:
        rel = f"{prefix}{sp}" if sp else (prefix if prefix else "./")
        sel = " selected" if c == lang_code else ""
        options_html.append(f'<option value="{rel}" data-lang="{c}"{sel}>{e(label)}</option>')
    options_str = "\n                    ".join(options_html)

    free_href = gum_utm(URLS["gFree"], lang_code, "header")

    return f"""    <header class="site-header">
        <div class="shell header-inner">
            <a class="brand-wordmark" href="{home_href}">
                <img class="brand-mark" src="{prefix}assets/favicon-192.png?v={ASSET_VER}" alt="VolpSound" width="28" height="28">
                <span>VolpSound</span>
            </a>

            <nav class="top-nav" aria-label="Main navigation">
                {nav_links_html}
            </nav>

            <div class="header-actions">
                <select class="lang-select" aria-label="Language">
                    {options_str}
                </select>
                <button type="button" class="icon-btn" data-theme-toggle aria-label="{e(theme_label)}" aria-pressed="false"></button>
                <a class="btn btn-primary btn-sm" href="{e(free_href)}" target="_blank" rel="noopener noreferrer" data-track="header_free">{e(cta_label)}</a>
                <button type="button" id="mobile-menu-btn" class="icon-btn mobile-menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="mobile-drawer">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg>
                </button>
            </div>
        </div>
    </header>
    <div id="mobile-drawer" class="mobile-drawer" aria-label="Mobile menu">
            {drawer_links_html}
            <div class="mobile-drawer-controls">
                <select class="lang-select" aria-label="Language">
                    {options_str}
                </select>
                <a class="btn btn-primary" href="{e(free_href)}" target="_blank" rel="noopener noreferrer" data-track="drawer_free">{e(cta_label)}</a>
            </div>
    </div>"""


def render_packs_section(lang_code, prefix, u, sec_num):
    d = DESC.get(lang_code, DESC["en"])
    free_tag = FREE_TAG.get(lang_code, FREE_TAG["en"])
    free_url = gum_utm(URLS["gFree"], lang_code, "store_featured")
    bundle_url = gum_utm(URLS["gAllAccess"], lang_code, "store_featured")
    store_url = gum_utm(URLS["gumroadStore"], lang_code, "store_bar")

    filters_html = "\n                    ".join(
        f'<button type="button" class="filter-tab" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(lbl)}</button>'
        for k, lbl in u["filters"]
    )

    individual_keys = ["NotchExt", "Long", "Clinical", "ExtAmbient", "Ultimate", "HighFreq"]
    cards_html = []
    for k in individual_keys:
        url, title, price, cat, spec, _rank = PRODUCTS[k]
        p_href = gum_utm(url, lang_code, "store_grid")
        cards_html.append(f"""                <a class="pack-card" data-category="{cat}" href="{e(p_href)}" target="_blank" rel="noopener noreferrer" data-track="pack_{PRODUCT_SLUG[k]}">
                    <div class="pack-top">
                        <span class="pack-title">{e(title)}</span>
                        <span class="pack-price">{e(price)}</span>
                    </div>
                    <div class="card-meta-line"><span>{e(spec)}</span><span aria-hidden="true">·</span><span>WAV</span></div>
                    <p class="card-text">{e(d[k])}</p>
                    <span class="pack-action">{e(u['viewPack'])} →</span>
                </a>""")

    return f"""        <section class="section" id="packs">
            <div class="shell">
                <div class="section-head">
                    <div class="section-head-copy">
                        <span class="section-num">{sec_num}</span>
                        <h2 class="section-title">{e(u['s1Title'])}</h2>
                        <p class="section-desc">{e(u['s1Desc'])}</p>
                    </div>
                    <div class="filter-tabs" role="group" aria-label="Filter packs">
                        {filters_html}
                    </div>
                </div>

                <div class="featured-grid">
                    <article class="featured-card">
                        <div class="featured-media">
                            <img src="{prefix}assets/sleep-night.jpg?v={ASSET_VER}" alt="VolpSound Free WAV Starter Pack" loading="lazy" width="960" height="720">
                        </div>
                        <div class="featured-body">
                            <div class="card-meta-line">
                                <span class="highlight-accent">{e(u['freeBadge'])}</span>
                                <span aria-hidden="true">·</span>
                                <span>{e(u['freeMeta'])}</span>
                            </div>
                            <h3 class="featured-title">{e(PRODUCTS['Free'][1])}</h3>
                            <p class="card-text">{e(d['Free'])}</p>
                            <div class="price-row">
                                <div class="price-group">
                                    <span class="price-now">{e(free_tag)}</span>
                                </div>
                                <a class="btn btn-primary" href="{e(free_url)}" target="_blank" rel="noopener noreferrer" data-track="featured_free">{e(u['freeBtn'])}</a>
                            </div>
                        </div>
                    </article>

                    <article class="featured-card bundle-card">
                        <div class="featured-media">
                            <img src="{prefix}assets/studio-wav.jpg?v={ASSET_VER}" alt="VolpSound All-Access WAV Bundle" loading="lazy" width="960" height="720">
                        </div>
                        <div class="featured-body">
                            <div class="card-meta-line">
                                <span class="highlight-gold">{e(u['bundleBadge'])}</span>
                                <span aria-hidden="true">·</span>
                                <span>{e(u['bundleMeta'])}</span>
                            </div>
                            <h3 class="featured-title">{e(PRODUCTS['AllAccess'][1])}</h3>
                            <p class="card-text">{e(d['AllAccess'])}</p>
                            <div class="price-row">
                                <div class="price-group">
                                    <span class="price-now">$19.99</span>
                                    <span class="price-strike">$40.00</span>
                                </div>
                                <a class="btn btn-secondary" href="{e(bundle_url)}" target="_blank" rel="noopener noreferrer" data-track="featured_bundle">{e(u['bundleBtn'])}</a>
                            </div>
                        </div>
                    </article>
                </div>

                <div class="packs-grid">
{chr(10).join(cards_html)}
                </div>

                <div class="store-footer-bar">
                    <span>{e(u['storeBarNote'])}</span>
                    <a class="btn btn-ghost btn-sm" href="{e(store_url)}" target="_blank" rel="noopener noreferrer" data-track="store_full">{e(u['storeBarBtn'])} →</a>
                </div>
            </div>
        </section>"""


def render_freq_section(lang_code, u, sec_num):
    chips_html = "\n                            ".join(
        f'<button type="button" class="freq-btn" data-hz="{f["hz"]}" aria-pressed="{"true" if f["hz"] == 6000 else "false"}">{e(f["label"])}</button>'
        for f in FREQUENCIES
    )

    return f"""        <section class="section" id="frequencies">
            <div class="shell">
                <div class="section-head">
                    <div class="section-head-copy">
                        <span class="section-num">{sec_num}</span>
                        <h2 class="section-title">{e(u['s2Title'])}</h2>
                        <p class="section-desc">{e(u['s2Desc'])}</p>
                    </div>
                </div>

                <div class="freq-finder" id="freq-finder">
                    <div class="freq-left">
                        <div class="freq-chips" id="freq-chips" role="group" aria-label="Frequency bands">
                            {chips_html}
                        </div>

                        <div class="spectrum-box">
                            <svg class="spectrum-svg" viewBox="0 0 600 124" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Acoustic notch filter spectrum">
                                <line x1="10" y1="38" x2="590" y2="38" stroke="rgba(148,163,184,0.16)" stroke-dasharray="4 4"/>
                                <line x1="10" y1="96" x2="590" y2="96" stroke="rgba(148,163,184,0.16)"/>
                                <path id="spectrum-notch-path" d="M 10 38 L 151 38 C 170 38, 175 96, 185 96 C 195 96, 200 38, 219 38 L 590 38" fill="none" stroke="var(--accent)" stroke-width="2.5" stroke-linecap="round"/>
                                <circle id="spectrum-notch-marker" cx="185" cy="96" r="4.5" fill="var(--accent)"/>
                                <text id="spectrum-notch-label" x="185" y="116" text-anchor="middle" fill="var(--text-muted)" font-size="11" font-family="JetBrains Mono, monospace">6.0 kHz</text>
                                <text x="16" y="24" fill="var(--text-dim)" font-size="10" font-family="JetBrains Mono, monospace">4.0 kHz</text>
                                <text x="584" y="24" text-anchor="end" fill="var(--text-dim)" font-size="10" font-family="JetBrains Mono, monospace">12.0 kHz</text>
                            </svg>
                        </div>

                        <div class="tone-controls">
                            <button type="button" class="btn btn-secondary btn-sm" id="tone-toggle-btn" aria-pressed="false">{e(u['tonePlay'])}</button>
                            <label class="tone-volume">
                                <span>{e(u['toneVol'])}</span>
                                <input id="tone-volume-slider" type="range" min="10" max="100" value="35" aria-label="{e(u['toneVol'])}">
                            </label>
                        </div>
                        <p class="tone-warn">{e(u['toneWarn'])}</p>
                    </div>

                    <div class="freq-right">
                        <div class="freq-selected-head">
                            <span class="freq-big" id="freq-selected-hz">6.0 kHz</span>
                            <div class="freq-stats-line tabular" id="freq-stats-line"></div>
                        </div>

                        <div class="freq-links-stack">
                            <a class="freq-link-row" id="freq-am-link" href="{FREQUENCIES[4]['am']}" target="_blank" rel="noopener noreferrer" data-track="apple_single_6000">
                                <span>
                                    <span class="freq-link-row-label">{e(u['amSingleLabel'])}</span>
                                    <span class="freq-link-row-sub">{e(u['amSingleSub'])}</span>
                                </span>
                                <span class="freq-link-arrow">→</span>
                            </a>
                            <a class="freq-link-row" id="freq-yt-link" href="{FREQUENCIES[4]['yt_es' if lang_code == 'es' else 'yt_en']}" target="_blank" rel="noopener noreferrer" data-track="yt_freq_6000">
                                <span>
                                    <span class="freq-link-row-label">{e(u['ytSessionLabel'])}</span>
                                    <span class="freq-link-row-sub tabular" id="freq-yt-sub">{e(FREQUENCIES[4]['yt_es_label' if lang_code == 'es' else 'yt_en_label'])}</span>
                                </span>
                                <span class="freq-link-arrow">→</span>
                            </a>
                            <a class="freq-link-row" id="freq-gum-link" href="{gum_utm(URLS['gClinical'], lang_code, 'freq_finder')}" target="_blank" rel="noopener noreferrer" data-track="gumroad_freq_6000">
                                <span>
                                    <span class="freq-link-row-label">{e(u['gumPackLabel'])}</span>
                                    <span class="freq-link-row-sub" id="freq-gum-sub">{e(u['gumPackSub'])}</span>
                                </span>
                                <span class="freq-link-arrow">→</span>
                            </a>
                        </div>

                        <div class="color-tracks-wrap" id="freq-colors-wrap">
                            <span class="color-tracks-label">{e(u['colorLabel'])}</span>
                            <div class="color-tracks-grid" id="freq-colors-grid"></div>
                        </div>
                    </div>
                </div>
            </div>
        </section>"""


def render_proof_section(lang_code, u, sec_num):
    bars_html = "\n                        ".join(
        f"""<div class="bar-row">
                            <span class="bar-hz">{e(row['label'])}</span>
                            <div class="bar-track" aria-hidden="true"><div class="bar-fill" style="width:{row['pct']}%"></div></div>
                            <span class="bar-val">{row['streams']:,}</span>
                        </div>"""
        for row in APPLE_TOP_TRACKS
    )

    yt_key = "es" if lang_code == "es" else "en"
    yt_rows = "\n                        ".join(
        f"""<a class="yt-item" href="{e(item['url'])}" target="_blank" rel="noopener noreferrer" data-track="yt_featured">
                            <span>
                                <span class="yt-item-title">{e(item['title'])}</span>
                                <span class="yt-item-meta">{e(item['meta'])}</span>
                            </span>
                            <span class="freq-link-arrow">→</span>
                        </a>"""
        for item in YT_FEATURED[yt_key]
    )

    return f"""        <section class="section" id="data">
            <div class="shell">
                <div class="section-head">
                    <div class="section-head-copy">
                        <span class="section-num">{sec_num}</span>
                        <h2 class="section-title">{e(u['s3Title'])}</h2>
                        <p class="section-desc">{e(u['s3Desc'])}</p>
                    </div>
                </div>

                <div class="proof-grid">
                    <div class="proof-panel">
                        <h3>{e(u['amChartTitle'])}</h3>
                        <div class="bar-chart">
                            {bars_html}
                        </div>
                        <p class="proof-footnote">{e(u['amChartNote'])}</p>
                    </div>
                    <div class="proof-panel">
                        <h3>{e(u['ytListTitle'])}</h3>
                        <div class="yt-list">
                            {yt_rows}
                        </div>
                        <p class="proof-footnote">{e(u['ytListNote'])}</p>
                    </div>
                </div>
            </div>
        </section>"""


def render_app_section(lang_code, u, sec_num):
    feats_html = "\n                            ".join(
        f"<li><strong>{e(ft)}</strong><span>{e(fd)}</span></li>" for ft, fd in u["appFeatures"]
    )
    app_href = play_utm(lang_code, "app_section")
    u_href = utils_url(lang_code)
    g_href = guia_url(lang_code)

    return f"""        <section class="section" id="app">
            <div class="shell">
                <div class="section-head">
                    <div class="section-head-copy">
                        <span class="section-num">{sec_num}</span>
                        <h2 class="section-title">{e(u['s4Title'])}</h2>
                        <p class="section-desc">{e(u['s4Desc'])}</p>
                    </div>
                </div>

                <div class="ecosystem-grid">
                    <div class="app-card">
                        <div class="app-card-head">
                            <div>
                                <div class="card-meta-line"><span>{e(u['appKicker'])}</span></div>
                                <h3 class="featured-title" style="margin-top:4px">{e(u['appName'])}</h3>
                            </div>
                            <span class="app-price">{e(u['appPrice'])}</span>
                        </div>
                        <p class="card-text">{e(u['appDesc'])}</p>
                        <ul class="feature-list">
                            {feats_html}
                        </ul>
                        <div class="hero-actions">
                            <a class="btn btn-primary" href="{e(app_href)}" target="_blank" rel="noopener noreferrer" data-track="play_store_section">{e(u['appBtn'])}</a>
                            <a class="btn btn-secondary" href="{e(u_href)}" target="_blank" rel="noopener noreferrer" data-track="utils_section">{e(u['appSubBtn'])}</a>
                        </div>
                    </div>

                    <div class="kindle-card">
                        <div class="card-meta-line"><span>{e(u['kindleKicker'])}</span></div>
                        <h3>{e(u['kindleTitle'])}</h3>
                        <p class="card-text">{e(u['kindleDesc'])}</p>
                        <div class="price-group">
                            <span class="price-now">{e(u['kindlePrice'])}</span>
                        </div>
                        <div class="kindle-card-actions">
                            <a class="btn btn-primary" href="{e(g_href)}" target="_blank" rel="noopener noreferrer" data-track="kindle_bridge">{e(u['kindleBtn'])}</a>
                            <a class="btn btn-ghost" href="{e(KINDLE_URL)}" target="_blank" rel="noopener noreferrer" data-track="kindle_amazon">{e(u['kindleAmzBtn'])} →</a>
                        </div>
                    </div>
                </div>
            </div>
        </section>"""


def render_channels_section(lang_code, u, sec_num):
    links = [URLS["apple"], URLS["spotify"], URLS["youtubeSub"], utils_url(lang_code)]
    keys = ["apple", "spotify", "youtube", "utils"]
    cards_html = "\n                    ".join(
        f"""<a class="channel-card" href="{e(url)}" target="_blank" rel="noopener noreferrer" data-track="channel_{k}">
                        <span class="channel-name"><span>{e(name)}</span><span aria-hidden="true">↗</span></span>
                        <p class="channel-desc">{e(desc)}</p>
                        <span class="channel-link-text">{e(cta)}</span>
                    </a>"""
        for (name, desc, cta), url, k in zip(u["channels"], links, keys)
    )

    return f"""        <section class="section" id="stream">
            <div class="shell">
                <div class="section-head">
                    <div class="section-head-copy">
                        <span class="section-num">{sec_num}</span>
                        <h2 class="section-title">{e(u['s5Title'])}</h2>
                        <p class="section-desc">{e(u['s5Desc'])}</p>
                    </div>
                </div>
                <div class="channels-grid">
                    {cards_html}
                </div>
            </div>
        </section>"""


def render_compare_section(u, sec_num):
    ths = "".join(f"<th>{e(c)}</th>" for c in u["cmpCols"])
    rows = "\n                            ".join(
        f"""<tr>
                                <td><strong>{e(name)}</strong><span>{e(sub)}</span></td>
                                <td class="cell-accent">{e(price)}</td>
                                <td>{e(best)}</td>
                                <td>{e(adv)}</td>
                            </tr>"""
        for name, sub, price, best, adv in u["cmpRows"]
    )

    return f"""        <section class="section">
            <div class="shell">
                <div class="section-head">
                    <div class="section-head-copy">
                        <span class="section-num">{sec_num}</span>
                        <h2 class="section-title">{e(u['s6Title'])}</h2>
                        <p class="section-desc">{e(u['s6Desc'])}</p>
                    </div>
                </div>
                <div class="table-wrap">
                    <table class="compare-table">
                        <thead><tr>{ths}</tr></thead>
                        <tbody>
                            {rows}
                        </tbody>
                    </table>
                </div>
            </div>
        </section>"""


def render_guides_section(lang_code, u, sec_num):
    gui = GUIDE_UI[lang_code]
    cards = []
    for idx, slug in enumerate(HOME_FEATURED_SLUGS, start=1):
        g = GUIDES[lang_code][slug]
        cards.append(f"""                    <a class="guide-card" href="guides/{slug}/">
                        <span class="guide-card-num tabular">{idx:02d}</span>
                        <span class="guide-card-title">{e(g['h1'])}</span>
                        <p class="guide-card-desc">{e(g['desc'])}</p>
                        <span class="guide-card-link">{e(gui['read'])} →</span>
                    </a>""")
    return f"""        <section class="section" id="guides">
            <div class="shell">
                <div class="section-head">
                    <div class="section-head-copy">
                        <span class="section-num">{sec_num}</span>
                        <h2 class="section-title">{e(u['guidesTitle'])}</h2>
                        <p class="section-desc">{e(u['guidesDesc'])}</p>
                    </div>
                </div>
                <div class="guides-grid">
{chr(10).join(cards)}
                </div>
                <div class="guides-more-row">
                    <span class="card-text">{e(u['guidesHubDesc'])}</span>
                    <a class="btn btn-secondary btn-sm" href="guides/" data-track="guides_hub_cta">{e(u['allGuidesBtn'])} →</a>
                </div>
            </div>
        </section>"""


def render_faq_section(u, sec_num):
    items = "\n                    ".join(
        f"""<details class="faq-item"{' open' if i == 0 else ''}>
                        <summary><span>{e(q)}</span><span class="faq-plus" aria-hidden="true">+</span></summary>
                        <div class="faq-body">{e(a)}</div>
                    </details>"""
        for i, (q, a) in enumerate(u["faqs"])
    )
    return f"""        <section class="section" id="faq">
            <div class="shell">
                <div class="section-head">
                    <div class="section-head-copy">
                        <span class="section-num">{sec_num}</span>
                        <h2 class="section-title">{e(u['faqTitle'])}</h2>
                    </div>
                </div>
                <div class="faq-list">
                    {items}
                </div>
            </div>
        </section>"""


def render_footer(lang_code, prefix, u):
    lang_links = " ".join(
        f'<a href="{prefix + sp if sp else (prefix if prefix else "./")}" hreflang="{c}" data-lang-choice="{c}" class="lang-link{" active" if c == lang_code else ""}">{e(lbl)}</a>'
        for c, lbl, sp in LANGS
    )
    return f"""    <footer class="site-footer">
        <div class="shell">
            <div class="footer-grid">
                <div>
                    <a class="brand-wordmark" href="{prefix}{lang_subpath(lang_code)}">
                        <img class="brand-mark" src="{prefix}assets/favicon-192.png?v={ASSET_VER}" alt="VolpSound" width="28" height="28">
                        <span>VolpSound</span>
                    </a>
                    <p class="footer-brand-desc">{e(u['footerDesc'])}</p>
                    <p class="footer-contact">{e(u['footerSupport'])} <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a></p>
                </div>
                <div>
                    <h3 class="footer-col-title">{e(u['footerCols'][0])}</h3>
                    <ul class="footer-links">
                        <li><a href="{e(gum_utm(URLS['gFree'], lang_code, 'footer'))}" target="_blank" rel="noopener noreferrer">{e(u['freeBtn'])}</a></li>
                        <li><a href="{e(gum_utm(URLS['gAllAccess'], lang_code, 'footer'))}" target="_blank" rel="noopener noreferrer">All-Access Bundle ($19.99)</a></li>
                        <li><a href="{e(gum_utm(URLS['gumroadStore'], lang_code, 'footer'))}" target="_blank" rel="noopener noreferrer">Gumroad Store</a></li>
                        <li><a href="{e(play_utm(lang_code, 'footer'))}" target="_blank" rel="noopener noreferrer">Android App ($2.99/mo)</a></li>
                    </ul>
                </div>
                <div>
                    <h3 class="footer-col-title">{e(u['footerCols'][1])}</h3>
                    <ul class="footer-links">
                        <li><a href="{e(URLS['youtubeSub'])}" target="_blank" rel="noopener noreferrer">YouTube @VolpSound</a></li>
                        <li><a href="{e(URLS['apple'])}" target="_blank" rel="noopener noreferrer">Apple Music</a></li>
                        <li><a href="{e(URLS['spotify'])}" target="_blank" rel="noopener noreferrer">Spotify</a></li>
                        <li><a href="{e(utils_url(lang_code))}" target="_blank" rel="noopener noreferrer">Web Tools</a></li>
                        <li><a href="{e(hub_url(lang_code))}" target="_blank" rel="noopener noreferrer">VolpSound Hub</a></li>
                        <li><a href="{e(guia_url(lang_code))}" target="_blank" rel="noopener noreferrer">Protocolo de 7 Noches</a></li>
                    </ul>
                </div>
            </div>

            <nav class="lang-footer-nav" aria-label="Languages">
                {lang_links}
            </nav>

            <div class="footer-bottom">
                <p class="disclaimer-text">{e(DISC.get(lang_code, DISC['en']))}</p>
                <p class="copyright">© 2026 VolpSound Audio. All rights reserved.</p>
            </div>
        </div>
    </footer>"""


def render_page(lang_code, subpath):
    u = UI_I18N[lang_code]
    prefix = "" if subpath == "" else "../"
    canonical = f"{SITE_BASE}/{subpath}"
    dir_attr = ' dir="rtl"' if lang_code == "ar" else ""
    auto_lang = (AUTO_LANG_SCRIPT % json.dumps([c for c, _, sp in LANGS if sp])) if subpath == "" else ""

    eyebrow_html = ' <span class="eyebrow-sep" aria-hidden="true">·</span> '.join(
        f"<span>{e(x)}</span>" for x in u["eyebrow"]
    )
    kpis_html = "\n                    ".join(
        f"""<div class="kpi-item">
                        <span class="kpi-value">{e(val)}</span>
                        <span class="kpi-label">{e(lbl)}</span>
                        <span class="kpi-source">{e(src)}</span>
                    </div>"""
        for val, lbl, src in u["kpis"]
    )

    # Smart ordering: ES prioritizes App ($2.99/mo) & Kindle + YouTube ES; EN & others lead with Gumroad + Apple Music
    if lang_code == "es":
        sections = [
            render_app_section(lang_code, u, "01."),
            render_freq_section(lang_code, u, "02."),
            render_packs_section(lang_code, prefix, u, "03."),
            render_proof_section(lang_code, u, "04."),
            render_channels_section(lang_code, u, "05."),
            render_compare_section(u, "06."),
            render_guides_section(lang_code, u, "07."),
            render_faq_section(u, "08."),
        ]
        hero_primary_url = play_utm(lang_code, "hero")
        hero_primary_label = u["appBtn"]
        hero_secondary_url = gum_utm(URLS["gFree"], lang_code, "hero")
        hero_secondary_label = u["heroCtaPrimary"]
    else:
        sections = [
            render_packs_section(lang_code, prefix, u, "01."),
            render_freq_section(lang_code, u, "02."),
            render_proof_section(lang_code, u, "03."),
            render_app_section(lang_code, u, "04."),
            render_channels_section(lang_code, u, "05."),
            render_compare_section(u, "06."),
            render_guides_section(lang_code, u, "07."),
            render_faq_section(u, "08."),
        ]
        hero_primary_url = gum_utm(URLS["gFree"], lang_code, "hero")
        hero_primary_label = u["heroCtaPrimary"]
        hero_secondary_url = "#frequencies"
        hero_secondary_label = u["heroCtaSecondary"]

    secondary_attrs = ' target="_blank" rel="noopener noreferrer"' if hero_secondary_url.startswith("http") else ""
    primary_attrs = ' target="_blank" rel="noopener noreferrer"' if hero_primary_url.startswith("http") else ""

    catalog_payload = {
        "freqs": FREQUENCIES,
        "notes": u["freqNoteMap"],
        "labels": {"play": u["tonePlay"], "stop": u["toneStop"], "gumSub": u["gumPackSub"]},
        "packNames": {PRODUCT_SLUG[k]: f"{PRODUCTS[k][1]} ({PRODUCTS[k][2]})" for k in PRODUCTS if PRODUCTS[k][2]},
    }

    json_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "name": "VolpSound",
                "url": f"{SITE_BASE}/",
                "email": SUPPORT_EMAIL,
                "logo": f"{SITE_BASE}/assets/volpsound-logo.jpg",
                "sameAs": [URLS["youtubeSub"], URLS["gumroadStore"], URLS["spotify"], URLS["apple"], URLS["app"], f"{UTILS_BASE}/", f"{HUB_BASE}/"],
            },
            {
                "@type": "WebSite",
                "name": "VolpSound",
                "url": f"{SITE_BASE}/",
                "inLanguage": lang_code,
                "publisher": {"@type": "Organization", "name": "VolpSound"},
            },
            {
                "@type": "WebPage",
                "name": u["pageTitle"],
                "description": u["metaDesc"],
                "url": canonical,
                "inLanguage": lang_code,
            },
            {
                "@type": "Product",
                "name": "VolpSound All-Access WAV Bundle (6 Packs · 68 WAVs)",
                "description": DESC.get(lang_code, DESC["en"])["AllAccess"],
                "brand": {"@type": "Brand", "name": "VolpSound"},
                "image": f"{SITE_BASE}/assets/studio-wav.jpg",
                "offers": {
                    "@type": "Offer",
                    "price": "19.99",
                    "priceCurrency": "USD",
                    "availability": "https://schema.org/InStock",
                    "url": URLS["gAllAccess"],
                },
            },
            {
                "@type": "SoftwareApplication",
                "name": u["appName"],
                "operatingSystem": "Android",
                "applicationCategory": "LifestyleApplication",
                "url": URLS["app"],
                "offers": {"@type": "Offer", "price": "2.99", "priceCurrency": "USD"},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in u["faqs"]
                ],
            },
        ],
    }, ensure_ascii=False, indent=2)

    return f"""<!DOCTYPE html>
<html lang="{lang_code}"{dir_attr}>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(u['pageTitle'])}</title>
    <meta name="description" content="{e(u['metaDesc'])}">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
    <meta name="theme-color" content="#090d14">
    <link rel="canonical" href="{canonical}">
{hreflang_home()}
    <meta property="og:type" content="website">
    <meta property="og:locale" content="{OG_LOCALES[lang_code]}">
    <meta property="og:site_name" content="VolpSound">
    <meta property="og:title" content="{e(u['pageTitle'])}">
    <meta property="og:description" content="{e(u['metaDesc'])}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{SITE_BASE}/assets/og-banner.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{e(u['pageTitle'])}">
    <meta name="twitter:description" content="{e(u['metaDesc'])}">
    <meta name="twitter:image" content="{SITE_BASE}/assets/og-banner.jpg">
    <link rel="preload" as="image" href="{prefix}assets/og-banner.jpg?v={ASSET_VER}">
    <link rel="icon" type="image/png" href="{prefix}assets/favicon-192.png?v={ASSET_VER}">
    <link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png?v={ASSET_VER}">
    <link rel="manifest" href="{prefix}manifest.webmanifest">
    {font_link(lang_code)}
    {THEME_INIT_SCRIPT}
    {auto_lang}
    <link rel="stylesheet" href="{prefix}style.css?v={ASSET_VER}">
    <script type="application/ld+json">
{json_ld}
    </script>
</head>
<body>
{render_header(lang_code, prefix, u['nav'], u['navCta'], u['themeToggle'])}

    <main>
        <section class="hero">
            <div class="shell">
                <div class="hero-grid">
                    <div class="hero-copy">
                        <div class="eyebrow">{eyebrow_html}</div>
                        <h1>{e(u['heroTitle'])}</h1>
                        <p class="hero-sub">{e(u['heroSub'])}</p>
                        <div class="hero-actions">
                            <a class="btn btn-primary" href="{e(hero_primary_url)}"{primary_attrs} data-track="hero_primary">{e(hero_primary_label)}</a>
                            <a class="btn btn-secondary" href="{e(hero_secondary_url)}"{secondary_attrs} data-track="hero_secondary">{e(hero_secondary_label)}</a>
                        </div>
                        <p class="hero-note">{e(u['heroNote'])}</p>
                    </div>
                    <div class="hero-visual">
                        <img src="{prefix}assets/og-banner.jpg?v={ASSET_VER}" alt="VolpSound — Relax. Focus. Sleep." width="1200" height="630">
                        <div class="hero-visual-scrim">
                            <div class="hero-visual-caption">{e(u['heroCap'])}</div>
                            <div class="hero-visual-title">{e(u['heroCapTitle'])}</div>
                        </div>
                    </div>
                </div>

                <div class="kpi-strip">
                    {kpis_html}
                </div>
            </div>
        </section>

{chr(10).join(sections)}
    </main>

{render_footer(lang_code, prefix, u)}

    <aside class="smart-cta-bar" id="volp-smart-cta-bar" aria-label="Quick actions">
        <span class="smart-cta-text">{e(u['smartBarText'])}</span>
        <a class="btn btn-primary btn-sm" data-smart-primary data-android-label="{e(u['smartBarPlay'])}" href="{e(gum_utm(URLS['gFree'], lang_code, 'smart_bar'))}" target="_blank" rel="noopener noreferrer" data-track="smart_primary">{e(u['smartBarFree'])}</a>
        <a class="btn btn-secondary btn-sm" data-smart-secondary data-free-label="{e(u['smartBarFree'])}" href="{e(URLS['apple'])}" target="_blank" rel="noopener noreferrer" data-track="smart_secondary">{e(u['smartBarApple'])}</a>
        <button type="button" class="smart-cta-close" aria-label="Close">&times;</button>
    </aside>

    <script>window.VOLPSOUND_CATALOG = {json.dumps(catalog_payload, ensure_ascii=False)};</script>
    <script src="{prefix}links.js?v={ASSET_VER}" defer></script>
</body>
</html>
"""


# ───────────────────────── GUÍAS SEO (288 artículos + 16 hubs) ─────────────────────────
def guide_hub_url(code):
    return f"{SITE_BASE}/{lang_subpath(code)}guides/"


def guide_url(code, slug):
    return f"{SITE_BASE}/{lang_subpath(code)}guides/{slug}/"


def guide_utm(url, slug, code, medium="guide"):
    return utm(url, "volpsoundm", medium, f"{GUIDE_META[slug]['utm']}_{code}")


def guide_hreflang(slug):
    lines = [f'    <link rel="alternate" hreflang="{c}" href="{guide_url(c, slug)}">' for c in GUIDE_LANGS]
    lines.append(f'    <link rel="alternate" hreflang="x-default" href="{guide_url("en", slug)}">')
    return "\n".join(lines)


def guide_hub_hreflang():
    lines = [f'    <link rel="alternate" hreflang="{c}" href="{guide_hub_url(c)}">' for c in GUIDE_LANGS]
    lines.append(f'    <link rel="alternate" hreflang="x-default" href="{guide_hub_url("en")}">')
    return "\n".join(lines)


def render_guide_freq_bridge(lang_code, slug, meta):
    hz_list = meta.get("freqs", [])
    if not hz_list:
        return ""
    rows = []
    for hz in hz_list:
        f = FREQ_MAP.get(hz)
        if not f:
            continue
        yt_u = f["yt_es"] if lang_code == "es" else f["yt_en"]
        yt_l = f["yt_es_label"] if lang_code == "es" else f["yt_en_label"]
        chips = [
            f'<a class="guide-bridge-link" href="{e(f["am"])}" target="_blank" rel="noopener noreferrer" data-track="guide_am_{hz}">Apple Music · {e(f["label"])} ↗</a>',
            f'<a class="guide-bridge-link" href="{e(yt_u)}" target="_blank" rel="noopener noreferrer" data-track="guide_yt_{hz}">YouTube · {e(yt_l)} ↗</a>',
        ]
        for cname, curl in f["colors"][:4]:
            chips.append(f'<a class="guide-bridge-link" href="{e(curl)}" target="_blank" rel="noopener noreferrer" data-track="guide_color_{hz}_{cname.lower()}">{e(cname)} {e(f["label"])}</a>')
        rows.append(f'<div class="guide-bridge-row"><span class="guide-bridge-hz">{e(f["label"])}</span>{"".join(chips)}</div>')
    if not rows:
        return ""
    heading = "Direct Frequency & Color Links" if lang_code != "es" else "Enlaces Directos por Frecuencia y Color"
    return f"""            <div class="guide-freq-bridge">
                <h3>{e(heading)}</h3>
                <div class="guide-bridge-group">
                    {"".join(rows)}
                </div>
            </div>"""


def render_guide_hub(lang_code):
    sub = lang_subpath(lang_code)
    prefix = "../" if sub == "" else "../../"
    u = UI_I18N[lang_code]
    gui = GUIDE_UI[lang_code]
    canonical = guide_hub_url(lang_code)
    cat_names = CAT_LABELS[lang_code]
    og_img = f"{SITE_BASE}/assets/og-banner.jpg"

    sections_html = []
    item_list = []
    pos = 1
    for cat_key, num in (("frequency", "01"), ("sleep", "02"), ("formats", "03")):
        cat_slugs = [s for s in ALL_GUIDE_SLUGS if GUIDE_CATEGORY_MAP[s] == cat_key]
        cards = []
        for slug in cat_slugs:
            g = GUIDES[lang_code][slug]
            item_list.append({
                "@type": "ListItem",
                "position": pos,
                "name": g["h1"],
                "url": guide_url(lang_code, slug),
            })
            pos += 1
            cards.append(f"""                    <a class="guide-card" href="{slug}/">
                        <span class="guide-card-num tabular">{pos - 1:02d}</span>
                        <span class="guide-card-title">{e(g['h1'])}</span>
                        <p class="guide-card-desc">{e(g['desc'])}</p>
                        <span class="guide-card-link">{e(gui['read'])} →</span>
                    </a>""")
        sections_html.append(f"""            <section class="guides-cat-block">
                <h2 class="guides-cat-heading"><span>{num}</span>{e(cat_names[cat_key])}</h2>
                <div class="guides-grid">
{chr(10).join(cards)}
                </div>
            </section>""")

    lang_links = " ".join(
        f'<a class="lang-link{" active" if c == lang_code else ""}" hreflang="{c}" href="{prefix}{lang_subpath(c)}guides/">{e(lbl)}</a>'
        for c, lbl, _ in LANGS if c in GUIDE_LANGS
    )

    json_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "name": u["guidesHubTitle"],
                "description": u["guidesHubDesc"],
                "url": canonical,
                "inLanguage": lang_code,
                "mainEntity": {"@type": "ItemList", "itemListElement": item_list},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "VolpSound", "item": f"{SITE_BASE}/{sub}"},
                    {"@type": "ListItem", "position": 2, "name": u["guidesHubTitle"], "item": canonical},
                ],
            },
        ],
    }, ensure_ascii=False, indent=2)

    return f"""<!DOCTYPE html>
<html lang="{lang_code}"{' dir="rtl"' if lang_code == "ar" else ""}>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(u['guidesHubTitle'])} | VolpSound</title>
    <meta name="description" content="{e(u['guidesHubDesc'])}">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
    <meta name="theme-color" content="#090d14">
    <link rel="canonical" href="{canonical}">
{guide_hub_hreflang()}
    <meta property="og:type" content="website">
    <meta property="og:locale" content="{OG_LOCALES[lang_code]}">
    <meta property="og:site_name" content="VolpSound">
    <meta property="og:title" content="{e(u['guidesHubTitle'])}">
    <meta property="og:description" content="{e(u['guidesHubDesc'])}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{og_img}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{e(u['guidesHubTitle'])}">
    <meta name="twitter:description" content="{e(u['guidesHubDesc'])}">
    <meta name="twitter:image" content="{og_img}">
    <link rel="icon" type="image/png" href="{prefix}assets/favicon-192.png?v={ASSET_VER}">
    <link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png?v={ASSET_VER}">
    {font_link(lang_code)}
    {THEME_INIT_SCRIPT}
    <link rel="stylesheet" href="{prefix}style.css?v={ASSET_VER}">
    <script type="application/ld+json">
{json_ld}
    </script>
</head>
<body>
{render_header(lang_code, prefix, u['nav'], u['navCta'], u['themeToggle'], is_guide=True)}

    <main class="shell" style="padding-bottom:64px;">
        <div class="guides-hub-hero">
            <a class="guide-breadcrumb" href="{prefix}{sub}">{e(u['guidesHubBack'])}</a>
            <div class="card-meta-line" style="margin-top:14px;"><span class="highlight-accent">{e(u['guidesHubKicker'])}</span></div>
            <h1>{e(u['guidesHubTitle'])}</h1>
            <p class="section-desc" style="margin-top:10px;max-width:62ch;">{e(u['guidesHubDesc'])}</p>
        </div>

{chr(10).join(sections_html)}

        <nav class="guide-more" style="margin-top:48px;" aria-label="{e(gui['readIn'])}">
            <p class="guide-langs">{e(gui['readIn'])}</p>
            <div class="lang-footer-nav">{lang_links}</div>
        </nav>
    </main>

{render_footer(lang_code, prefix, u)}
    <script src="{prefix}links.js?v={ASSET_VER}" defer></script>
</body>
</html>
"""


def render_guide(lang_code, slug):
    sub = lang_subpath(lang_code)
    prefix = "../../" if sub == "" else "../../../"
    g = GUIDES[lang_code][slug]
    ui = GUIDE_UI[lang_code]
    u = UI_I18N[lang_code]
    meta = GUIDE_META[slug]
    is_new_bridge = slug in BRIDGE_META
    pub_date = BRIDGE_DATE if is_new_bridge else GUIDE_DATE
    canonical = guide_url(lang_code, slug)
    og_img = f"{SITE_BASE}/assets/og-banner.jpg"
    logo_img = f"{SITE_BASE}/assets/volpsound-logo.jpg"

    prod_key = meta["gum"][1:]  # e.g. gUltimate -> Ultimate
    prod_title = PRODUCTS[prod_key][1]
    prod_price = PRODUCTS[prod_key][2]
    prod_desc = DESC.get(lang_code, DESC["en"])[prod_key]

    body = [f'<p class="lead">{e(g["intro"])}</p>']
    for h2, paras, bullets in g["secs"]:
        body.append(f"<h2>{e(h2)}</h2>")
        body.extend(f"<p>{e(p)}</p>" for p in paras)
        if bullets:
            body.append("<ul>" + "".join(f"<li>{e(b)}</li>" for b in bullets) + "</ul>")
    body_html = "\n            ".join(body)

    freq_bridge_html = render_guide_freq_bridge(lang_code, slug, meta) if is_new_bridge else ""

    faqs = g.get("faqs", [])
    faq_html = ""
    if faqs:
        items = "\n                    ".join(
            f"""<details class="faq-item"{' open' if i == 0 else ''}>
                        <summary><span>{e(q)}</span><span class="faq-plus" aria-hidden="true">+</span></summary>
                        <div class="faq-body">{e(a)}</div>
                    </details>"""
            for i, (q, a) in enumerate(faqs)
        )
        faq_html = f"""            <section class="guide-faqs">
                <h2>FAQ</h2>
                <div class="faq-list">
                    {items}
                </div>
            </section>"""

    apple = guide_utm(URLS["apple"], slug, lang_code)
    gum = guide_utm(URLS[meta["gum"]], slug, lang_code)
    free = guide_utm(URLS["gFree"], slug, lang_code, medium="guide_free")
    yt = guide_utm(URLS["youtubeSub"], slug, lang_code)
    play = play_utm(lang_code, f"guide_{meta['utm']}")
    kindle_btn = ""
    if meta.get("kindle") and lang_code in ("es", "en"):
        k_lbl = "Guía Kindle · 7 Noches" if lang_code == "es" else "Kindle Guide (ES)"
        kindle_btn = f'\n                    <a class="btn btn-ghost" href="{e(guia_url(lang_code))}" target="_blank" rel="noopener noreferrer" data-track="guide_kindle">{e(k_lbl)}</a>'
    utils_btn = f'\n                    <a class="btn btn-ghost" href="{e(utils_url(lang_code))}" target="_blank" rel="noopener noreferrer" data-track="guide_utils">Web Tools</a>'

    disc_text = APP_SAFE_DISC[lang_code] if meta.get("app_focus") else ui["disc"]

    lang_links = " ".join(
        f'<a class="lang-link{" active" if c == lang_code else ""}" hreflang="{c}" href="{prefix}{lang_subpath(c)}guides/{slug}/">{e(lbl)}</a>'
        for c, lbl, _ in LANGS if c in GUIDE_LANGS
    )
    if meta.get("app_focus"):
        more_slugs = [s for s in ("looping-wav-files-for-sleep-speakers", "apple-music-gapless-settings-for-sound-masking", "10-hour-black-screen-sleep-audio", "rain-sounds-for-sleep-and-focus", "white-noise-vs-pink-noise-vs-brown-noise", "sound-masking-vs-complete-silence-at-night") if s != slug]
    else:
        same_cat = [s for s in ALL_GUIDE_SLUGS if s != slug and GUIDE_CATEGORY_MAP[s] == GUIDE_CATEGORY_MAP[slug]][:4]
        other_cat = [s for s in ALL_GUIDE_SLUGS if s != slug and s not in same_cat][:2]
        more_slugs = same_cat + other_cat
    more = "".join(
        f'<li><a href="{prefix}{sub}guides/{s}/">{e(GUIDES[lang_code][s]["h1"])}</a></li>'
        for s in more_slugs
    )

    graph = [
        {
            "@type": "Article",
            "headline": g["h1"],
            "description": g["desc"],
            "inLanguage": lang_code,
            "datePublished": pub_date,
            "dateModified": LASTMOD,
            "mainEntityOfPage": canonical,
            "image": og_img,
            "author": {"@type": "Organization", "name": "VolpSound", "url": f"{SITE_BASE}/"},
            "publisher": {"@type": "Organization", "name": "VolpSound", "logo": {"@type": "ImageObject", "url": logo_img}},
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "VolpSound", "item": f"{SITE_BASE}/{sub}"},
                {"@type": "ListItem", "position": 2, "name": u["guidesTitle"], "item": guide_hub_url(lang_code)},
                {"@type": "ListItem", "position": 3, "name": g["h1"], "item": canonical},
            ],
        },
    ]
    if faqs:
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faqs
            ],
        })
    json_ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)

    meta_date_lbl = LASTMOD if is_new_bridge else ui["published"]
    primary_cta = (
        f'<a class="btn btn-primary" href="{e(play)}" target="_blank" rel="noopener noreferrer" data-track="guide_play">Google Play ($2.99/mo)</a>\n'
        f'                    <a class="btn btn-secondary" href="{e(free)}" target="_blank" rel="noopener noreferrer" data-track="guide_free">{e(FREE_LABEL.get(lang_code, FREE_LABEL["en"]))}</a>'
        if meta.get("app_focus")
        else f'<a class="btn btn-primary" href="{e(free)}" target="_blank" rel="noopener noreferrer" data-track="guide_free">{e(FREE_LABEL.get(lang_code, FREE_LABEL["en"]))}</a>\n'
        f'                    <a class="btn btn-secondary" href="{e(gum)}" target="_blank" rel="noopener noreferrer" data-track="guide_pack">{e(ui["gum"])}</a>'
    )

    return f"""<!DOCTYPE html>
<html lang="{lang_code}"{' dir="rtl"' if lang_code == "ar" else ""}>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(g['title'])}</title>
    <meta name="description" content="{e(g['desc'])}">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
    <meta name="theme-color" content="#090d14">
    <link rel="canonical" href="{canonical}">
{guide_hreflang(slug)}
    <meta property="og:type" content="article">
    <meta property="og:locale" content="{OG_LOCALES[lang_code]}">
    <meta property="og:site_name" content="VolpSound">
    <meta property="og:title" content="{e(g['title'])}">
    <meta property="og:description" content="{e(g['desc'])}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{og_img}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{e(g['title'])}">
    <meta name="twitter:description" content="{e(g['desc'])}">
    <meta name="twitter:image" content="{og_img}">
    <link rel="icon" type="image/png" href="{prefix}assets/favicon-192.png?v={ASSET_VER}">
    <link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png?v={ASSET_VER}">
    {font_link(lang_code)}
    {THEME_INIT_SCRIPT}
    <link rel="stylesheet" href="{prefix}style.css?v={ASSET_VER}">
    <script type="application/ld+json">
{json_ld}
    </script>
</head>
<body>
{render_header(lang_code, prefix, u['nav'], u['navCta'], u['themeToggle'], is_guide=True)}

    <main class="shell guide-shell">
        <article class="guide-article">
            <a class="guide-breadcrumb" href="{prefix}{sub}guides/">← {e(u['guidesTitle'])}</a>
            <h1 class="guide-title">{e(g['h1'])}</h1>
            <p class="guide-meta">VolpSound · <time datetime="{pub_date}">{e(meta_date_lbl)}</time></p>
            {body_html}
{freq_bridge_html}
{faq_html}

            <aside class="guide-cta">
                <h2>{e(ui['ctaH'])}</h2>
                <p>{e(ui['ctaP'])}</p>
                <div class="guide-product">
                    <strong>{e(prod_title)} · {e(prod_price)} USD</strong>
                    <span>{e(prod_desc)}</span>
                </div>
                <div class="guide-buttons">
                    {primary_cta}
                    <a class="btn btn-ghost" href="{e(apple)}" target="_blank" rel="noopener noreferrer" data-track="guide_apple">{e(ui['apple'])}</a>
                    {f'<a class="btn btn-ghost" href="{e(gum)}" target="_blank" rel="noopener noreferrer" data-track="guide_pack">{e(ui["gum"])}</a>' if meta.get("app_focus") else f'<a class="btn btn-ghost" href="{e(play)}" target="_blank" rel="noopener noreferrer" data-track="guide_play">Google Play</a>'}
                    <a class="btn btn-ghost" href="{e(yt)}" target="_blank" rel="noopener noreferrer" data-track="guide_yt">YouTube</a>{kindle_btn}{utils_btn}
                </div>
            </aside>

            <aside class="guide-disclaimer">
                <strong>{e(ui['discH'])}.</strong> {e(disc_text)}
            </aside>

            <nav class="guide-more" aria-label="{e(ui['more'])}">
                <h2>{e(ui['more'])}</h2>
                <ul>{more}</ul>
                <p class="guide-related-cats"><a href="{prefix}{sub}guides/">{e(u['allGuidesBtn'])} →</a></p>
                <p class="guide-langs">{e(ui['readIn'])}</p>
                <div class="lang-footer-nav">{lang_links}</div>
            </nav>
        </article>
    </main>

{render_footer(lang_code, prefix, u)}
    <script src="{prefix}links.js?v={ASSET_VER}" defer></script>
</body>
</html>
"""


def build_guides():
    count = 0
    hubs = 0
    for code in GUIDE_LANGS:
        sub = lang_subpath(code)
        hub_dir = os.path.join(sub, "guides") if sub else "guides"
        os.makedirs(hub_dir, exist_ok=True)
        with open(os.path.join(hub_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(render_guide_hub(code))
        hubs += 1
        for slug in ALL_GUIDE_SLUGS:
            out_dir = os.path.join(sub, "guides", slug) if sub else os.path.join("guides", slug)
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
                f.write(render_guide(code, slug))
            count += 1
    return hubs, count


def build_sitemap():
    alt_block = "\n".join(
        f'    <xhtml:link rel="alternate" hreflang="{c}" href="{SITE_BASE}/{sp}"/>' for c, _, sp in LANGS
    ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE_BASE}/"/>'

    urls_xml = []
    for c, _, sp in LANGS:
        prio = "1.0" if c == "en" else "0.9"
        urls_xml.append(f"""  <url>
    <loc>{SITE_BASE}/{sp}</loc>
{alt_block}
    <lastmod>{LASTMOD}</lastmod>
    <priority>{prio}</priority>
  </url>""")

    hub_alts = "\n".join(
        f'    <xhtml:link rel="alternate" hreflang="{c}" href="{guide_hub_url(c)}"/>' for c in GUIDE_LANGS
    ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{guide_hub_url("en")}"/>'
    for c in GUIDE_LANGS:
        urls_xml.append(f"""  <url>
    <loc>{guide_hub_url(c)}</loc>
{hub_alts}
    <lastmod>{LASTMOD}</lastmod>
    <priority>0.85</priority>
  </url>""")

    for slug in ALL_GUIDE_SLUGS:
        alts = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{c}" href="{guide_url(c, slug)}"/>' for c in GUIDE_LANGS
        ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{guide_url("en", slug)}"/>'
        for c in GUIDE_LANGS:
            urls_xml.append(f"""  <url>
    <loc>{guide_url(c, slug)}</loc>
{alts}
    <lastmod>{LASTMOD}</lastmod>
    <priority>0.8</priority>
  </url>""")

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
{chr(10).join(urls_xml)}
</urlset>
"""


if __name__ == "__main__":
    for code, _, subpath in LANGS:
        out_path = os.path.join(subpath, "index.html") if subpath else "index.html"
        if subpath:
            os.makedirs(subpath, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(render_page(code, subpath))
    n_hubs, n_guides = build_guides()
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(build_sitemap())
    total_urls = len(LANGS) + n_hubs + n_guides
    print(f"OK: 16 home pages, {n_hubs} guide hubs, {n_guides} guide pages, sitemap.xml ({total_urls} URLs, lastmod={LASTMOD})")
