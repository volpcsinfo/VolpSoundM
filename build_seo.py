import os
import json
import html
from products_data import PRODUCTS, apply_products
from guides_content import (GUIDE_LANGS, GUIDE_DATE, GUIDE_META, GUIDE_SLUGS, UI as GUIDE_UI, A as GUIDES)

BASE_URL = "https://volpcsinfo.github.io/VolpSoundM"
UTILS_BASE = "https://volpcsinfo.github.io/utilsvolpsound"
HUB_BASE = "https://volpcsinfo.github.io/volpsound-hub"

LANGS = [('en', '🇺🇸 English', ''), ('es', '🇪🇸 Español', 'es/'), ('de', '🇩🇪 Deutsch', 'de/'), ('fr', '🇫🇷 Français', 'fr/'), ('it', '🇮🇹 Italiano', 'it/'), ('pt', '🇧🇷 Português', 'pt/'), ('ja', '🇯🇵 日本語', 'ja/'), ('ko', '🇰🇷 한국어', 'ko/'), ('ar', '🇸🇦 العربية', 'ar/'), ('tr', '🇹🇷 Türkçe', 'tr/'), ('ru', '🇷🇺 Русский', 'ru/'), ('nl', '🇳🇱 Nederlands', 'nl/'), ('el', '🇬🇷 Ελληνικά', 'el/'), ('hi', '🇮🇳 हिन्दी', 'hi/'), ('zh', '🇨🇳 简体中文', 'zh/'), ('sv', '🇸🇪 Svenska', 'sv/')]

URLS = {
    "youtubeSub": "https://youtube.com/@volpsound?sub_confirmation=1",
    "app": "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp",
    "gumroadStore": "https://volpsound.gumroad.com",
    "spotify": "https://open.spotify.com/intl-es/artist/13FTmj2I6k1Cp0mE8f2nvO?si=wnLcuiNARVCcVZN-f3CS2A",
    "apple": "https://music.apple.com/es/artist/volpsound/1885946987",
    "gNotchExt": "https://volpsound.gumroad.com/l/oxpgry",
    "gHighFreq": "https://volpsound.gumroad.com/l/flkeeh",
    "gExtAmbient": "https://volpsound.gumroad.com/l/mlkgtv",
    "gClinical": "https://volpsound.gumroad.com/l/bdhtq",
    "gUltimate": "https://volpsound.gumroad.com/l/wnuwyt",
    "utilsEn": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
    "utilsEs": "https://volpcsinfo.github.io/utilsvolpsound/es/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link"
}

# ── Ecosistema: textos de captación y aviso (16 idiomas) ──
FREE_LABEL = {'ar': 'حزمة عيّنة WAV مجانية (Gumroad)',
 'de': 'Kostenloses WAV-Starterpaket (Gumroad)',
 'el': 'Δωρεάν πακέτο δείγματος WAV (Gumroad)',
 'en': 'Free WAV sample pack (Gumroad)',
 'es': 'Pack de muestra WAV gratis (Gumroad)',
 'fr': "Pack d'essai WAV gratuit (Gumroad)",
 'hi': 'मुफ़्त WAV सैंपल पैक (Gumroad)',
 'it': 'Pack di prova WAV gratuito (Gumroad)',
 'ja': '無料WAVサンプルパック（Gumroad）',
 'ko': '무료 WAV 샘플 팩 (Gumroad)',
 'nl': 'Gratis WAV-proefpakket (Gumroad)',
 'pt': 'Pack de amostra WAV grátis (Gumroad)',
 'ru': 'Бесплатный WAV-пакет для пробы (Gumroad)',
 'sv': 'Gratis WAV-provpaket (Gumroad)',
 'tr': 'Ücretsiz WAV örnek paketi (Gumroad)',
 'zh': '免费WAV试用包（Gumroad）'}
DISC = {'ar': 'صوت وظيفي للاسترخاء والتركيز وحجب الأصوات. ليس جهازًا طبيًا ولا يغني عن الرعاية المتخصصة. أبقِ مستوى الصوت منخفضًا.',
 'de': 'Funktionales Audio für Entspannung, Fokus und Klangmaskierung. Kein Medizinprodukt und kein Ersatz für professionelle Betreuung. Lautstärke niedrig halten.',
 'el': 'Λειτουργικός ήχος για χαλάρωση, συγκέντρωση και συγκάλυψη ήχων. Δεν είναι ιατρική συσκευή και δεν αντικαθιστά την επαγγελματική φροντίδα. Κρατήστε χαμηλή την ένταση.',
 'en': 'Functional audio for relaxation, focus and sound masking. Not a medical device; it does not replace professional care. Keep the volume low.',
 'es': 'Audio funcional para relajación, enfoque y enmascaramiento sonoro. No es un dispositivo médico ni sustituye la atención profesional. Mantén el volumen bajo.',
 'fr': "Audio fonctionnel pour la détente, la concentration et le masquage sonore. Ce n'est pas un dispositif médical et ne remplace pas un suivi professionnel. Gardez un volume bas.",
 'hi': 'आराम, फ़ोकस और साउंड मास्किंग के लिए फ़ंक्शनल ऑडियो। यह चिकित्सा उपकरण नहीं है और पेशेवर देखभाल का विकल्प नहीं है। आवाज़ कम रखें।',
 'it': "Audio funzionale per rilassamento, concentrazione e mascheramento sonoro. Non è un dispositivo medico e non sostituisce l'assistenza professionale. Tieni il volume basso.",
 'ja': 'リラックス・集中・サウンドマスキングのための機能性オーディオです。医療機器ではなく、専門的なケアの代わりにはなりません。音量は小さめにしてください。',
 'ko': '휴식, 집중, 사운드 마스킹을 위한 기능성 오디오입니다. 의료기기가 아니며 전문적인 진료를 대체하지 않습니다. 볼륨은 낮게 유지하세요.',
 'nl': 'Functionele audio voor ontspanning, focus en geluidsmaskering. Geen medisch hulpmiddel en geen vervanging voor professionele zorg. Houd het volume laag.',
 'pt': 'Áudio funcional para relaxamento, foco e mascaramento sonoro. Não é um dispositivo médico nem substitui acompanhamento profissional. Mantenha o volume baixo.',
 'ru': 'Функциональное аудио для расслабления, концентрации и звукового маскирования. Это не медицинское устройство и не заменяет профессиональную помощь. Держите громкость низкой.',
 'sv': 'Funktionellt ljud för avslappning, fokus och ljudmaskering. Inte en medicinteknisk produkt och ersätter inte professionell vård. Håll volymen låg.',
 'tr': 'Rahatlama, odaklanma ve ses maskeleme için işlevsel ses. Tıbbi cihaz değildir ve profesyonel bakımın yerini tutmaz. Ses seviyesini düşük tutun.',
 'zh': '用于放松、专注和声音遮蔽的功能性音频。它不是医疗器械，也不能替代专业诊疗。请将音量调低。'}

def home_utm(url, lang_code, medium="home"):
    """Añade UTM a los enlaces de Gumroad de la home (campaña = producto_idioma)."""
    if "gumroad.com" not in url:
        return url
    slug = url.rstrip("/").split("/")[-1] if "/l/" in url else "store"
    if "/l/" not in url:
        url = url.rstrip("/") + "/"
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=volpsoundm&utm_medium={medium}&utm_campaign={slug}_{lang_code}"

def hub_url(lang_code, page="gumroad", medium="home"):
    sub = next(sp for c, _, sp in LANGS if c == lang_code)
    return f"{HUB_BASE}/{sub}{page}/?utm_source=volpsoundm&utm_medium={medium}&utm_campaign=hub_{lang_code}"


T = {
    "en": {
        "pageTitle": "VolpSound | Sound Masking, WAV Audio & Official App",
        "metaDesc": "Uncompressed WAV audio for sound masking, deep sleep, focus, and content creators. Free sample pack included.",
        "tagline": "Functional Sound Masking, Soundscapes & Uncompressed WAV Audio",
        "bio": "Precision frequencies and seamless uncompressed loops designed for sound masking, deep sleep, focus, and media production.",
        "badges": [
            "🎧 Uncompressed WAV Audio",
            "🛡️ Secure Checkout (Gumroad / Google)",
            "📜 Royalty-Free License"
        ],
        "social": "Direct access & official channels",
        "copy": "© 2026 VolpSound Audio. All rights reserved.",
        "utilsLabel": "Free Web Tools & Calculators",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Subscribe & Daily Audio Tool",
            "🛒 Official Gumroad Store & WAV Bundles (Direct Download)",
            "🎵 Music Streaming Platforms"
        ],
        "ytMainTitle": "Subscribe to VolpSound on YouTube",
        "ytMainDesc": "Join 11-hour sleep and focus sessions, black-screen sleep loops, sound masking, and deep focus frequencies.",
        "appTitle": "VolpSound Audio Generator (Android App)",
        "appDesc": "Generate custom frequencies, color noises, and ambient soundscapes on your phone via Google Play.",
        "storeTitle": "Explore Full WAV Store on Gumroad",
        "storeDesc": "Browse all uncompressed WAV packs and licensing options in our official Gumroad storefront.",
        "spDesc": "Stream our soundscapes and relaxation tracks continuously on Spotify.",
        "amDesc": "Enjoy high-quality VolpSound audio directly on Apple Music.",
        "ytmDesc": "Listen to official tracks and extended loops on YouTube / YouTube Music.",
        "storeTag": "Full Store",
        "listen": "Listen",
        "subscribe": "Subscribe",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Extended 3:30 notch-filtered tracks across 4.0 kHz – 12.0 kHz for targeted tinnitus masking and relief.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Focused high-frequency notch audio targeting 11.5 kHz and 12.0 kHz tonal ringing.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Extended 3.5-minute seamless ambient and sleep tracks, ideal for video editing, podcasts, and relaxation.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Comprehensive clinical notched noise bundle engineered for structured tinnitus sound therapy.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Complete collection of ambient soundscapes, sleep audio, and color noise loops in uncompressed WAV.",
        "tUltimate": "$12 USD"
    },
    "es": {
        "pageTitle": "VolpSound | Enmascaramiento Sonoro, Audio WAV y App Oficial",
        "metaDesc": "Audio WAV sin compresión para enmascaramiento sonoro, sueño profundo, enfoque y creadores de contenido. Incluye pack de muestra gratis.",
        "tagline": "Audio Funcional, Paisajes Sonoros & Audio WAV",
        "bio": "Frecuencias de precisión y bucles limpios sin compresión diseñados para el enmascaramiento sonoro, descanso profundo, enfoque y producción multimedia.",
        "badges": [
            "🎧 Audio WAV Sin Compresión",
            "🛡️ Pago Seguro (Gumroad / Google)",
            "📜 Licencia Royalty-Free"
        ],
        "social": "Acceso directo y canales oficiales",
        "copy": "© 2026 VolpSound Audio. Todos los derechos reservados.",
        "utilsLabel": "Herramientas Web y Calculadoras Gratis",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/es/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Suscríbete y Herramienta Diaria",
            "🛒 Tienda Oficial en Gumroad y Paquetes WAV (Descarga Directa)",
            "🎵 Plataformas de Streaming Musical"
        ],
        "ytMainTitle": "Suscríbete a VolpSound en YouTube",
        "ytMainDesc": "Accede a sesiones de 11 horas para dormir y concentrarte, pantalla negra para dormir, enmascaramiento sonoro y enfoque profundo.",
        "appTitle": "Generador de Audio VolpSound (App Android)",
        "appDesc": "Crea frecuencias, ruidos de color y ambientes personalizados desde tu móvil en Google Play.",
        "storeTitle": "Ver Toda la Tienda WAV en Gumroad",
        "storeDesc": "Explora todos los paquetes de audio WAV sin compresión y licencias en nuestra tienda oficial de Gumroad.",
        "spDesc": "Escucha nuestros paisajes sonoros y pistas de relajación en streaming continuo en Spotify.",
        "amDesc": "Disfruta de la mejor calidad de audio de VolpSound directamente en Apple Music.",
        "ytmDesc": "Escucha pistas oficiales y bucles extendidos en YouTube / YouTube Music.",
        "storeTag": "Tienda Completa",
        "listen": "Escuchar",
        "subscribe": "Suscribirse",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Pistas extendidas de 3:30 con filtro de muesca entre 4.0 kHz y 12.0 kHz para enmascaramiento y alivio del tinnitus.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Paquete de muesca de alta frecuencia enfocado en pitidos agudos de 11.5 kHz y 12.0 kHz.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Pistas extendidas de 3.5 minutos sin cortes abruptos, ideales para edición de video, podcasts y relajación.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Bundle clínico de terapia sonora con ruido con muesca para alivio dirigido del tinnitus.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Colección completa de paisajes ambientales, sueño y ruidos de color en calidad WAV sin compresión.",
        "tUltimate": "$12 USD"
    },
    "de": {
        "pageTitle": "VolpSound | Klinische Klangtherapie, WAV-Audio & Offizielle App",
        "metaDesc": "Unkomprimiertes WAV-Audio zur Tinnitus-Linderung, für tiefen Schlaf, Fokus und Content Creator.",
        "tagline": "Klinische Klangtherapie, Klanglandschaften & Unkomprimiertes WAV-Audio",
        "bio": "Präzisionsfrequenzen und nahtlose unkomprimierte Loops zur Tinnitus-Linderung, für tiefen Schlaf, Fokus und Medienproduktion.",
        "badges": [
            "🎧 Unkomprimiertes WAV-Audio",
            "🛡️ Sicherer Kauf (Gumroad / Google)",
            "📜 Lizenzfrei (Royalty-Free)"
        ],
        "social": "Direktzugriff & offizielle Kanäle",
        "copy": "© 2026 VolpSound Audio. Alle Rechte vorbehalten.",
        "utilsLabel": "Kostenlose Web-Tools & Rechner",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Kanal abonnieren & tägliches Audio-Tool",
            "🛒 Offizieller Gumroad-Shop & WAV-Pakete (Direktdownload)",
            "🎵 Musik-Streaming-Plattformen"
        ],
        "ytMainTitle": "VolpSound auf YouTube abonnieren",
        "ytMainDesc": "11-Stunden-Klangtherapien, Black-Screen-Schlafloops, Tinnitus-Maskierung und Fokus-Frequenzen.",
        "appTitle": "VolpSound Audio-Generator (Android-App)",
        "appDesc": "Erstellen Sie therapeutische Frequenzen, Farbrauschen und Klangwelten direkt auf Ihrem Smartphone über Google Play.",
        "storeTitle": "Gesamten WAV-Shop auf Gumroad ansehen",
        "storeDesc": "Entdecken Sie alle unkomprimierten WAV-Pakete und Lizenzen in unserem offiziellen Gumroad-Shop.",
        "spDesc": "Hören Sie unsere Klanglandschaften und Entspannungstracks im Stream auf Spotify.",
        "amDesc": "Genießen Sie VolpSound in hoher Audioqualität direkt auf Apple Music.",
        "ytmDesc": "Entdecken Sie offizielle Tracks und erweiterte Loops auf YouTube / YouTube Music.",
        "storeTag": "Alle Pakete",
        "listen": "Anhören",
        "subscribe": "Abonnieren",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Erweiterte 3:30-Notch-Tracks von 4,0 kHz bis 12,0 kHz zur gezielten Tinnitus-Maskierung.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Hochfrequenz-Notch-Paket speziell für 11,5 kHz und 12,0 kHz.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Erweiterte 3,5-Minuten-Tracks ohne harte Schnitte, ideal für Videos, Podcasts und Entspannung.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Umfassendes Notch-Klangtherapie-Bundle für gezielte Tinnitus-Unterstützung.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Komplettpaket mit Ambient-, Schlaf- und Farbrausch-Loops in unkomprimierter WAV-Qualität.",
        "tUltimate": "$12 USD"
    },
    "fr": {
        "pageTitle": "VolpSound | Thérapie Sonore, Audio WAV & Application Officielle",
        "metaDesc": "Audio WAV non compressé pour le soulagement des acouphènes, le sommeil profond et la concentration.",
        "tagline": "Thérapie Sonore Clinique, Paysages Sonores & Audio WAV Non Compressé",
        "bio": "Fréquences de précision et boucles sans compression conçues pour le soulagement des acouphènes, le sommeil profond et la concentration.",
        "badges": [
            "🎧 Audio WAV Non Compressé",
            "🛡️ Paiement Sécurisé (Gumroad / Google)",
            "📜 Licence Libre de Droits"
        ],
        "social": "Accès direct et chaînes officielles",
        "copy": "© 2026 VolpSound Audio. Tous droits réservés.",
        "utilsLabel": "Outils Web Gratuits & Calculateurs",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 S'abonner & Outil Audio Quotidien",
            "🛒 Boutique Gumroad & Packs WAV (Téléchargement Direct)",
            "🎵 Plateformes de Streaming Musical"
        ],
        "ytMainTitle": "S'abonner à VolpSound sur YouTube",
        "ytMainDesc": "Sessions de thérapie sonore de 11 h, boucles écran noir pour dormir, masquage des acouphènes et concentration.",
        "appTitle": "Générateur Audio VolpSound (App Android)",
        "appDesc": "Créez vos propres fréquences thérapeutiques et bruits colorés directement depuis votre mobile sur Google Play.",
        "storeTitle": "Voir toute la boutique WAV sur Gumroad",
        "storeDesc": "Parcourez tous nos packs audio WAV non compressés et options de licence dans notre boutique officielle.",
        "spDesc": "Écoutez nos paysages sonores et pistes de relaxation en continu sur Spotify.",
        "amDesc": "Profitez de la qualité audio VolpSound directement sur Apple Music.",
        "ytmDesc": "Découvrez les pistes officielles et boucles étendues sur YouTube / YouTube Music.",
        "storeTag": "Boutique",
        "listen": "Écouter",
        "subscribe": "S'abonner",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Pistes étendues de 3:30 avec filtre coupe-bande de 4,0 kHz à 12,0 kHz pour le soulagement des acouphènes.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Pack haute fréquence ciblant les sifflements à 11,5 kHz et 12,0 kHz.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Pistes étendues de 3,5 minutes sans coupure, idéales pour le montage vidéo, podcasts et détente.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Bundle clinique de thérapie sonore par bruit filtré pour le soulagement ciblé des acouphènes.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Collection complète d'ambiances, sommeil et bruits colorés en WAV non compressé.",
        "tUltimate": "$12 USD"
    },
    "it": {
        "pageTitle": "VolpSound | Terapia del Suono, Audio WAV e App Ufficiale",
        "metaDesc": "Audio WAV non compresso per il sollievo dall'acufene, il sonno profondo, la concentrazione e i creator.",
        "tagline": "Terapia del Suono Clinica, Paesaggi Sonori & Audio WAV Non Compresso",
        "bio": "Frequenze di precisione e loop continui senza compressione progettati per il sollievo dall'acufene, il sonno profondo e la concentrazione.",
        "badges": [
            "🎧 Audio WAV Non Compresso",
            "🛡️ Pagamento Sicuro (Gumroad / Google)",
            "📜 Licenza Royalty-Free"
        ],
        "social": "Accesso diretto e canali ufficiali",
        "copy": "© 2026 VolpSound Audio. Tutti i diritti riservati.",
        "utilsLabel": "Strumenti Web Gratuiti & Calcolatori",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Iscriviti & Strumento Audio Quotidiano",
            "🛒 Store Gumroad e Pacchetti WAV (Download Diretto)",
            "🎵 Piattaforme di Streaming Musicale"
        ],
        "ytMainTitle": "Iscriviti a VolpSound su YouTube",
        "ytMainDesc": "Sessioni di terapia sonora da 11 ore, schermo nero per il sonno, mascheramento acufeni e focus profondo.",
        "appTitle": "Generatore Audio VolpSound (App Android)",
        "appDesc": "Crea frequenze terapeutiche personalizzate, rumori colorati e ambienti sonori dal tuo dispositivo su Google Play.",
        "storeTitle": "Esplora tutto lo Store WAV su Gumroad",
        "storeDesc": "Scopri tutti i pacchetti audio WAV non compressi e le opzioni di licenza nel nostro store ufficiale.",
        "spDesc": "Ascolta i nostri paesaggi sonori e tracce rilassanti in streaming su Spotify.",
        "amDesc": "Goditi l'audio VolpSound direttamente su Apple Music.",
        "ytmDesc": "Esplora tracce ufficiali e loop estesi su YouTube / YouTube Music.",
        "storeTag": "Store WAV",
        "listen": "Ascolta",
        "subscribe": "Iscriviti",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Tracce estese da 3:30 con filtro notch da 4,0 kHz a 12,0 kHz per il sollievo mirato dall'acufene.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Pacchetto notch ad alta frequenza mirato a 11,5 kHz e 12,0 kHz.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Tracce estese da 3,5 minuti senza tagli bruschi, ideali per montaggio video, podcast e relax.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Bundle clinico di terapia sonora notch per il sollievo mirato dall'acufene.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Collezione completa di ambienti, sonno e rumori colorati in qualità WAV non compressa.",
        "tUltimate": "$12 USD"
    },
    "pt": {
        "pageTitle": "VolpSound | Terapia Sonora, Áudio WAV e App Oficial",
        "metaDesc": "Áudio WAV sem compressão para alívio do zumbido, sono profundo, foco e criadores de conteúdo.",
        "tagline": "Terapia Sonora Clínica, Paisagens Sonoras & Áudio WAV Sem Compressão",
        "bio": "Frequências de precisão e loops contínuos sem compressão, criados para o alívio do zumbido, sono profundo, foco e produção de mídia.",
        "badges": [
            "🎧 Áudio WAV Sem Compressão",
            "🛡️ Pagamento Seguro (Gumroad / Google)",
            "📜 Licença Royalty-Free"
        ],
        "social": "Acesso direto e canais oficiais",
        "copy": "© 2026 VolpSound Audio. Todos os direitos reservados.",
        "utilsLabel": "Ferramentas Web Gratuitas & Calculadoras",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Inscreva-se & Ferramenta Diária",
            "🛒 Loja Oficial no Gumroad e Pacotes WAV (Download Direto)",
            "🎵 Plataformas de Streaming Musical"
        ],
        "ytMainTitle": "Inscreva-se na VolpSound no YouTube",
        "ytMainDesc": "Sessões de terapia sonora de 11h, tela preta para dormir, mascaramento de zumbido e foco profundo.",
        "appTitle": "Gerador de Áudio VolpSound (App Android)",
        "appDesc": "Crie frequências terapêuticas, ruídos coloridos e ambientes sonoros personalizados direto do seu celular no Google Play.",
        "storeTitle": "Ver Toda a Loja WAV no Gumroad",
        "storeDesc": "Explore todos os pacotes de áudio WAV sem compressão e licenças na nossa loja oficial do Gumroad.",
        "spDesc": "Ouça nossas paisagens sonoras e faixas de relaxamento no Spotify.",
        "amDesc": "Aproveite o áudio da VolpSound diretamente no Apple Music.",
        "ytmDesc": "Explore faixas oficiais e loops estendidos no YouTube / YouTube Music.",
        "storeTag": "Loja WAV",
        "listen": "Ouvir",
        "subscribe": "Inscrever-se",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Faixas estendidas de 3:30 com filtro notch de 4,0 kHz a 12,0 kHz para alívio do zumbido.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Pacote notch de alta frequência focado em 11,5 kHz e 12,0 kHz.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Faixas estendidas de 3,5 minutos sem cortes bruscos, ideais para edição de vídeo, podcasts e relaxamento.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Bundle clínico de terapia sonora notch para alívio direcionado do zumbido.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Coleção completa de ambientes, sono e ruídos coloridos em WAV sem compressão.",
        "tUltimate": "$12 USD"
    },
    "ja": {
        "pageTitle": "VolpSound | サウンドセラピー・非圧縮WAVオーディオ・公式アプリ",
        "metaDesc": "耳鳴りの緩和、深い睡眠、集中、コンテンツ制作のための非圧縮WAVオーディオ。",
        "tagline": "臨床サウンドセラピー、サウンドスケープ＆非圧縮WAVオーディオ",
        "bio": "耳鳴りの緩和、深い睡眠、集中、メディア制作のために設計された、高精度の周波数とシームレスな非圧縮ループ。",
        "badges": [
            "🎧 非圧縮WAVオーディオ",
            "🛡️ 安全な決済 (Gumroad / Google)",
            "📜 ロイヤリティフリーライセンス"
        ],
        "social": "ダイレクトアクセス＆公式チャンネル",
        "copy": "© 2026 VolpSound Audio. All rights reserved.",
        "utilsLabel": "無料Webツール＆計算機",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 チャンネル登録＆毎日使えるアプリ",
            "🛒 Gumroad公式ストア＆WAVバンドル（直接ダウンロード）",
            "🎵 音楽ストリーミングプラットフォーム"
        ],
        "ytMainTitle": "YouTubeでVolpSoundをチャンネル登録",
        "ytMainDesc": "11時間のサウンドセラピー、ブラックスクリーン睡眠ループ、耳鳴りマスキング、集中用周波数を配信中。",
        "appTitle": "VolpSound オーディオジェネレーター (Androidアプリ)",
        "appDesc": "Google Playから、治療用周波数、カラーノイズ、アンビエントサウンドをスマートフォンで自由に作成できます。",
        "storeTitle": "Gumroadの全WAVストアを見る",
        "storeDesc": "公式Gumroadストアで、非圧縮WAVパックとライセンスを確認できます。",
        "spDesc": "Spotifyでサウンドスケープとリラックストラックをストリーミング再生。",
        "amDesc": "Apple MusicでVolpSoundの高音質オーディオを楽しめます。",
        "ytmDesc": "YouTube / YouTube Musicで公式トラックや拡張ループを聴く。",
        "storeTag": "公式ストア",
        "listen": "聴く",
        "subscribe": "登録",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "4.0kHz〜12.0kHzの耳鳴り緩和・マスキング向け3分30秒ノッチフィルター音源。",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "11.5kHzおよび12.0kHzの高音域耳鳴りに特化したノッチパック。",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "動画編集やポッドキャスト、リラックスに最適な3.5分拡張トラック。",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "耳鳴りサウンドセラピー向けに設計されたノッチノイズバンドル。",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "アンビエント、睡眠、カラーノイズのループを収録した非圧縮WAVパック。",
        "tUltimate": "$12 USD"
    },
    "ko": {
        "pageTitle": "VolpSound | 사운드 테라피, 무손실 WAV 오디오 & 공식 앱",
        "metaDesc": "이명 완화, 깊은 수면, 집중, 콘텐츠 제작을 위한 무압축 WAV 오디오.",
        "tagline": "임상 사운드 테라피, 사운드스케이프 & 무손실 WAV 오디오",
        "bio": "이명 완화, 깊은 수면, 집중, 미디어 제작을 위해 설계된 정밀 주파수와 끊김 없는 무압축 루프.",
        "badges": [
            "🎧 무압축 WAV 오디오",
            "🛡️ 안전 결제 (Gumroad / Google)",
            "📜 로열티 프리 라이선스"
        ],
        "social": "바로가기 및 공식 채널",
        "copy": "© 2026 VolpSound Audio. All rights reserved.",
        "utilsLabel": "무료 웹 도구 및 계산기",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 구독하기 및 매일 쓰는 오디오 앱",
            "🛒 Gumroad 공식 스토어 및 WAV 번들 (직접 다운로드)",
            "🎵 음악 스트리밍 플랫폼"
        ],
        "ytMainTitle": "YouTube에서 VolpSound 구독하기",
        "ytMainDesc": "11시간 사운드 테라피, 블랙스크린 수면 루프, 이명 마스킹 및 집중 주파수를 만나보세요.",
        "appTitle": "VolpSound 오디오 제너레이터 (Android 앱)",
        "appDesc": "Google Play에서 치료용 주파수, 컬러 노이즈, 앰비언트 사운드를 스마트폰으로 직접 만들어 보세요.",
        "storeTitle": "Gumroad 전체 WAV 스토어 보기",
        "storeDesc": "공식 Gumroad 스토어에서 무압축 WAV 팩과 라이선스 옵션을 확인하세요.",
        "spDesc": "Spotify에서 사운드스케이프와 휴식 트랙을 스트리밍으로 들어보세요.",
        "amDesc": "Apple Music에서 VolpSound의 고음질 오디오를 즐기세요.",
        "ytmDesc": "YouTube / YouTube Music에서 공식 트랙과 확장 루프를 감상하세요.",
        "storeTag": "공식 스토어",
        "listen": "듣기",
        "subscribe": "구독",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "이명 완화 및 마스킹을 위한 4.0kHz~12.0kHz 확장 3:30 노치 필터 트랙.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "11.5kHz 및 12.0kHz 고주파 이명을 겨냥한 노치 팩.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "영상 편집, 팟캐스트 및 휴식에 이상적인 3.5분 확장 트랙.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "이명 사운드 테라피를 위해 설계된 노치 노이즈 번들.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "앰비언트, 수면 및 컬러 노이즈 루프를 담은 무압축 WAV 패키지.",
        "tUltimate": "$12 USD"
    },
    "ar": {
        "pageTitle": "VolpSound | العلاج الصوتي، ملفات WAV غير المضغوطة والتطبيق الرسمي",
        "metaDesc": "ملفات صوتية WAV غير مضغوطة لتخفيف طنين الأذن، النوم العميق، التركيز وصنّاع المحتوى.",
        "tagline": "العلاج الصوتي الدقيق، المشاهد الصوتية وملفات WAV غير المضغوطة",
        "bio": "ترددات دقيقة وحلقات صوتية متواصلة بدون ضغط مصممة لتخفيف طنين الأذن، النوم العميق، التركيز والإنتاج الإعلامي.",
        "badges": [
            "🎧 صوت WAV غير مضغوط",
            "🛡️ دفع آمن (Gumroad / Google)",
            "📜 ترخيص خالٍ من حقوق الملكية"
        ],
        "social": "الوصول المباشر والقنوات الرسمية",
        "copy": "© 2026 VolpSound Audio. جميع الحقوق محفوظة.",
        "utilsLabel": "أدوات ويب وحاسبات مجانية",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 اشترك وتطبيق الصوت اليومي",
            "🛒 متجر Gumroad الرسمي وحزم WAV (تنزيل مباشر)",
            "🎵 منصات البث الموسيقي"
        ],
        "ytMainTitle": "اشترك في قناة VolpSound على يوتيوب",
        "ytMainDesc": "جلسات علاج صوتي لمدة 11 ساعة، شاشة سوداء للنوم، إخفاء طنين الأذن وترددات التركيز العميق.",
        "appTitle": "مولد الصوت VolpSound (تطبيق أندرويد)",
        "appDesc": "أنشئ ترددات علاجية وضوضاء ملونة ومشاهد صوتية مخصصة على هاتفك عبر Google Play.",
        "storeTitle": "استكشف متجر WAV الكامل على Gumroad",
        "storeDesc": "تصفح جميع حزم الصوت WAV غير المضغوطة وخيارات الترخيص في متجرنا الرسمي على Gumroad.",
        "spDesc": "استمع إلى المشاهد الصوتية ومقاطع الاسترخاء بشكل متواصل على Spotify.",
        "amDesc": "استمتع بصوت VolpSound عالي الجودة مباشرة على Apple Music.",
        "ytmDesc": "استمع إلى المقاطع الرسمية والحلقات الطويلة على YouTube / YouTube Music.",
        "storeTag": "المتجر الكامل",
        "listen": "استمع",
        "subscribe": "اشترك",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "مقاطع ممتدة لمدة 3:30 بمرشح ثلمي (4.0 – 12.0 كيلوهرتز) لإخفاء وتخفيف طنين الأذن.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "حزمة مرشح عالي التردد تستهدف طنين الأذن الحاد عند 11.5 و12.0 كيلوهرتز.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "مقاطع محيطية ونوم ممتدة لمدة 3.5 دقيقة مثالية للمونتاج والبودكاست والاسترخاء.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "حزمة علاج صوتي شاملة بالضوضاء المرشحة لتخفيف طنين الأذن بشكل موجه.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "مجموعة كاملة من الأجواء المحيطية وأصوات النوم والضوضاء الملونة بصيغة WAV.",
        "tUltimate": "$12 USD"
    },
    "tr": {
        "pageTitle": "VolpSound | Ses Terapisi, WAV Ses Paketleri & Resmi Uygulama",
        "metaDesc": "Tinnitus rahatlaması, derin uyku, odaklanma ve içerik üreticileri için sıkıştırılmamış WAV ses dosyaları.",
        "tagline": "Klinik Ses Terapisi, Ses Manzaraları & Sıkıştırılmamış WAV Ses",
        "bio": "Tinnitus rahatlaması, derin uyku, odaklanma ve medya üretimi için tasarlanmış hassas frekanslar ve kesintisiz WAV döngüleri.",
        "badges": [
            "🎧 Sıkıştırılmamış WAV Ses",
            "🛡️ Güvenli Ödeme (Gumroad / Google)",
            "📜 Telifsiz (Royalty-Free) Lisans"
        ],
        "social": "Doğrudan erişim ve resmi kanallar",
        "copy": "© 2026 VolpSound Audio. Tüm hakları saklıdır.",
        "utilsLabel": "Ücretsiz Web Araçları ve Hesaplayıcılar",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Abone Ol & Günlük Ses Aracı",
            "🛒 Resmi Gumroad Mağazası & WAV Paketleri (Doğrudan İndirme)",
            "🎵 Müzik Yayın Platformları"
        ],
        "ytMainTitle": "YouTube'da VolpSound'a Abone Ol",
        "ytMainDesc": "11 saatlik ses terapisi seansları, siyah ekran uyku döngüleri, tinnitus maskeleme ve derin odak frekansları.",
        "appTitle": "VolpSound Ses Üreteci (Android Uygulaması)",
        "appDesc": "Google Play üzerinden telefonunuzda özel terapötik frekanslar, renkli gürültüler ve ortam sesleri oluşturun.",
        "storeTitle": "Gumroad'daki Tüm WAV Mağazasını Keşfet",
        "storeDesc": "Resmi Gumroad mağazamızda tüm sıkıştırılmamış WAV paketlerini ve lisans seçeneklerini inceleyin.",
        "spDesc": "Ses manzaralarımızı ve rahatlama parçalarımızı Spotify'da kesintisiz dinleyin.",
        "amDesc": "Yüksek kaliteli VolpSound seslerinin keyfini doğrudan Apple Music'te çıkarın.",
        "ytmDesc": "Resmi parçaları ve uzun döngüleri YouTube / YouTube Music'te dinleyin.",
        "storeTag": "Tüm Mağaza",
        "listen": "Dinle",
        "subscribe": "Abone Ol",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Hedefli tinnitus maskelemesi için 4.0 kHz – 12.0 kHz aralığında 3:30 çentik filtreli parçalar.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "11.5 kHz ve 12.0 kHz tiz çınlamayı hedefleyen yüksek frekanslı çentik paketi.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Video kurgu, podcast ve rahatlama için ideal 3,5 dakikalık kesintisiz ortam ve uyku parçaları.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Yapılandırılmış tinnitus ses terapisi için kapsamlı klinik çentikli gürültü paketi.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Sıkıştırılmamış WAV formatında ortam sesleri, uyku ve renkli gürültü koleksiyonu.",
        "tUltimate": "$12 USD"
    },
    "ru": {
        "pageTitle": "VolpSound | Звуковая терапия, WAV-аудио и официальное приложение",
        "metaDesc": "Несжатое WAV-аудио для облегчения тиннитуса, глубокого сна, концентрации и создания контента.",
        "tagline": "Клиническая звуковая терапия, саундскейпы и несжатое WAV-аудио",
        "bio": "Точные частоты и бесшовные несжатые лупы для облегчения шума в ушах, глубокого сна, фокусировки и медиапроизводства.",
        "badges": [
            "🎧 Несжатое WAV-аудио",
            "🛡️ Безопасная оплата (Gumroad / Google)",
            "📜 Лицензия Royalty-Free"
        ],
        "social": "Прямой доступ и официальные каналы",
        "copy": "© 2026 VolpSound Audio. Все права защищены.",
        "utilsLabel": "Бесплатные веб-инструменты и калькуляторы",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Подписка и ежедневный аудио-инструмент",
            "🛒 Официальный магазин Gumroad и наборы WAV (прямая загрузка)",
            "🎵 Музыкальные стриминговые платформы"
        ],
        "ytMainTitle": "Подписаться на VolpSound в YouTube",
        "ytMainDesc": "11-часовые сеансы звуковой терапии, лупы для сна с чёрным экраном, маскировка тиннитуса и частоты для фокуса.",
        "appTitle": "Генератор звука VolpSound (приложение Android)",
        "appDesc": "Создавайте терапевтические частоты, цветные шумы и звуковые ландшафты на смартфоне через Google Play.",
        "storeTitle": "Открыть полный магазин WAV на Gumroad",
        "storeDesc": "Просмотрите все наборы несжатого WAV-аудио и варианты лицензий в нашем официальном магазине Gumroad.",
        "spDesc": "Слушайте наши саундскейпы и треки для релаксации в Spotify.",
        "amDesc": "Наслаждайтесь высоким качеством звука VolpSound в Apple Music.",
        "ytmDesc": "Слушайте официальные треки и длинные лупы на YouTube / YouTube Music.",
        "storeTag": "Весь магазин",
        "listen": "Слушать",
        "subscribe": "Подписаться",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Расширенные треки 3:30 с режекторным фильтром 4.0 – 12.0 кГц для маскировки и облегчения тиннитуса.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Высокочастотный режекторный пакет для звона на частотах 11.5 кГц и 12.0 кГц.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Бесшовные треки по 3,5 минуты для видеомонтажа, подкастов и отдыха.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Комплексный клинический набор режекторного шума для терапии тиннитуса.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Полная коллекция эмбиента, звуков для сна и цветных шумов в несжатом WAV.",
        "tUltimate": "$12 USD"
    },
    "nl": {
        "pageTitle": "VolpSound | Geluidstherapie, WAV-audio & Officiële App",
        "metaDesc": "Ongecomprimeerde WAV-audio voor tinnitusverlichting, diepe slaap, focus en contentcreators.",
        "tagline": "Klinische Geluidstherapie, Soundscapes & Ongecomprimeerde WAV-audio",
        "bio": "Precisiefrequenties en naadloze ongecomprimeerde loops voor tinnitusverlichting, diepe slaap, concentratie en mediaproductie.",
        "badges": [
            "🎧 Ongecomprimeerde WAV-audio",
            "🛡️ Veilig Betalen (Gumroad / Google)",
            "📜 Royalty-Free Licentie"
        ],
        "social": "Directe toegang & officiële kanalen",
        "copy": "© 2026 VolpSound Audio. Alle rechten voorbehouden.",
        "utilsLabel": "Gratis Webtools & Calculators",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Abonneer & Dagelijkse Audiotool",
            "🛒 Officiële Gumroad-winkel & WAV-bundels (Directe Download)",
            "🎵 Muziekstreamingplatforms"
        ],
        "ytMainTitle": "Abonneer je op VolpSound op YouTube",
        "ytMainDesc": "11 uur durende geluidstherapiesessies, slaaploops met zwart scherm, tinnitusmaskering en focusfrequenties.",
        "appTitle": "VolpSound Audiogenerator (Android-app)",
        "appDesc": "Genereer therapeutische frequenties, kleurruis en soundscapes op je telefoon via Google Play.",
        "storeTitle": "Bekijk de volledige WAV-winkel op Gumroad",
        "storeDesc": "Ontdek alle ongecomprimeerde WAV-pakketten en licentieopties in onze officiële Gumroad-winkel.",
        "spDesc": "Stream onze soundscapes en ontspanningstracks onafgebroken op Spotify.",
        "amDesc": "Geniet rechtstreeks van hoogwaardige VolpSound-audio op Apple Music.",
        "ytmDesc": "Luister naar officiële tracks en verlengde loops op YouTube / YouTube Music.",
        "storeTag": "Volledige Winkel",
        "listen": "Luisteren",
        "subscribe": "Abonneren",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Verlengde notch-gefilterde tracks van 3:30 tussen 4,0 kHz en 12,0 kHz voor gerichte tinnitusmaskering.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Hoogfrequent notch-pakket gericht op hoge pieptonen van 11,5 kHz en 12,0 kHz.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Naadloze ambient- en slaaptracks van 3,5 minuten, ideaal voor videobewerking, podcasts en ontspanning.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Uitgebreide klinische notch-geluidstherapiebundel voor gerichte tinnitusverlichting.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Complete collectie ambient-, slaap- en kleurruisloops in ongecomprimeerde WAV-kwaliteit.",
        "tUltimate": "$12 USD"
    },
    "el": {
        "pageTitle": "VolpSound | Ηχοθεραπεία, Ήχος WAV & Επίσημη Εφαρμογή",
        "metaDesc": "Ασυμπίεστος ήχος WAV για ανακούφιση από εμβοές, βαθύ ύπνο, συγκέντρωση και δημιουργούς περιεχομένου.",
        "tagline": "Κλινική Ηχοθεραπεία, Ηχοτοπία & Ασυμπίεστος Ήχος WAV",
        "bio": "Συχνότητες ακριβείας και συνεχείς ασυμπίεστοι βρόχοι για ανακούφιση εμβοών, βαθύ ύπνο, εστίαση και παραγωγή πολυμέσων.",
        "badges": [
            "🎧 Ασυμπίεστος Ήχος WAV",
            "🛡️ Ασφαλής Πληρωμή (Gumroad / Google)",
            "📜 Άδεια Royalty-Free"
        ],
        "social": "Άμεση πρόσβαση & επίσημα κανάλια",
        "copy": "© 2026 VolpSound Audio. Με επιφύλαξη παντός δικαιώματος.",
        "utilsLabel": "Δωρεάν Εργαλεία Web & Υπολογιστές",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Εγγραφή & Καθημερινό Εργαλείο Ήχου",
            "🛒 Επίσημο Κατάστημα Gumroad & Πακέτα WAV (Άμεση Λήψη)",
            "🎵 Πλατφόρμες Streaming Μουσικής"
        ],
        "ytMainTitle": "Εγγραφείτε στο VolpSound στο YouTube",
        "ytMainDesc": "Συνεδρίες ηχοθεραπείας 11 ωρών, ύπνος με μαύρη οθόνη, κάλυψη εμβοών και συχνότητες βαθιάς συγκέντρωσης.",
        "appTitle": "Γεννήτρια Ήχου VolpSound (Εφαρμογή Android)",
        "appDesc": "Δημιουργήστε θεραπευτικές συχνότητες, έγχρωμους θορύβους και ηχοτοπία στο κινητό σας μέσω Google Play.",
        "storeTitle": "Εξερευνήστε όλο το κατάστημα WAV στο Gumroad",
        "storeDesc": "Δείτε όλα τα ασυμπίεστα πακέτα WAV και τις επιλογές αδειοδότησης στο επίσημο κατάστημά μας.",
        "spDesc": "Ακούστε τα ηχοτοπία και τα κομμάτια χαλάρωσης συνεχόμενα στο Spotify.",
        "amDesc": "Απολαύστε υψηλής ποιότητας ήχο VolpSound απευθείας στο Apple Music.",
        "ytmDesc": "Ακούστε επίσημα κομμάτια και εκτεταμένους βρόχους στο YouTube / YouTube Music.",
        "storeTag": "Πλήρες Κατάστημα",
        "listen": "Ακούστε",
        "subscribe": "Εγγραφή",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Εκτεταμένα κομμάτια 3:30 με φίλτρο εγκοπής 4.0 kHz – 12.0 kHz για στοχευμένη ανακούφιση εμβοών.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Πακέτο υψηλών συχνοτήτων εστιασμένο σε εμβοές 11.5 kHz και 12.0 kHz.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Συνεχή κομμάτια 3,5 λεπτών, ιδανικά για επεξεργασία βίντεο, podcast και χαλάρωση.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Ολοκληρωμένο κλινικό πακέτο ηχοθεραπείας με φιλτραρισμένο θόρυβο για εμβοές.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Πλήρης συλλογή ηχοτοπίων, ύπνου και έγχρωμων θορύβων σε ασυμπίεστο WAV.",
        "tUltimate": "$12 USD"
    },
    "hi": {
        "pageTitle": "VolpSound | साउंड थेरेपी, WAV ऑडियो और आधिकारिक ऐप",
        "metaDesc": "टिनिटस राहत, गहरी नींद, एकाग्रता और कंटेंट क्रिएटर्स के लिए अनकंप्रेस्ड WAV ऑडियो।",
        "tagline": "क्लिनिकल साउंड थेरेपी, साउंडस्केप्स और अनकंप्रेस्ड WAV ऑडियो",
        "bio": "टिनिटस राहत, गहरी नींद, फोकस और मीडिया प्रोडक्शन के लिए तैयार की गई सटीक फ़्रीक्वेंसी और निर्बाध WAV लूप्स।",
        "badges": [
            "🎧 अनकंप्रेस्ड WAV ऑडियो",
            "🛡️ सुरक्षित भुगतान (Gumroad / Google)",
            "📜 रॉयल्टी-फ्री लाइसेंस"
        ],
        "social": "सीधा लिंक और आधिकारिक चैनल",
        "copy": "© 2026 VolpSound Audio. सर्वाधिकार सुरक्षित।",
        "utilsLabel": "मुफ़्त वेब टूल्स और कैलकुलेटर",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 सब्सक्राइब करें और दैनिक ऑडियो टूल",
            "🛒 आधिकारिक Gumroad स्टोर और WAV बंडल (सीधा डाउनलोड)",
            "🎵 म्यूज़िक स्ट्रीमिंग प्लेटफ़ॉर्म"
        ],
        "ytMainTitle": "YouTube पर VolpSound को सब्सक्राइब करें",
        "ytMainDesc": "11 घंटे के साउंड थेरेपी सेशन, ब्लैक-स्क्रीन स्लीप लूप्स, टिनिटस मास्किंग और डीप फोकस फ़्रीक्वेंसी से जुड़ें।",
        "appTitle": "VolpSound ऑडियो जेनरेटर (Android ऐप)",
        "appDesc": "Google Play के माध्यम से अपने फ़ोन पर कस्टम थेरेप्यूटिक फ़्रीक्वेंसी, कलर नॉइज़ और साउंडस्केप बनाएं।",
        "storeTitle": "Gumroad पर पूरा WAV स्टोर देखें",
        "storeDesc": "हमारे आधिकारिक Gumroad स्टोर पर सभी अनकंप्रेस्ड WAV पैक और लाइसेंस विकल्प देखें।",
        "spDesc": "Spotify पर हमारे साउंडस्केप और रिलैक्सेशन ट्रैक लगातार सुनें।",
        "amDesc": "सीधे Apple Music पर उच्च-गुणवत्ता वाले VolpSound ऑडियो का आनंद लें।",
        "ytmDesc": "YouTube / YouTube Music पर आधिकारिक ट्रैक और लंबे लूप्स सुनें।",
        "storeTag": "पूरा स्टोर",
        "listen": "सुनें",
        "subscribe": "सब्सक्राइब",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "टिनिटस मास्किंग और राहत के लिए 4.0 kHz – 12.0 kHz के बीच 3:30 नॉच-फ़िल्टर्ड ट्रैक।",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "11.5 kHz और 12.0 kHz की तीखी घंटी जैसी आवाज़ के लिए उच्च-फ़्रीक्वेंसी नॉच पैक।",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "वीडियो एडिटिंग, पॉडकास्ट और रिलैक्सेशन के लिए आदर्श 3.5 मिनट के निर्बाध ट्रैक।",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "संरचित टिनिटस साउंड थेरेपी के लिए व्यापक क्लिनिकल नॉच्ड नॉइज़ बंडल।",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "अनकंप्रेस्ड WAV में एम्बिएंट साउंडस्केप, स्लीप ऑडियो और कलर नॉइज़ लूप्स का पूरा संग्रह।",
        "tUltimate": "$12 USD"
    },
    "zh": {
        "pageTitle": "VolpSound | 声音疗愈、无损 WAV 音频与官方应用",
        "metaDesc": "专为耳鸣缓解、深度睡眠、专注力提升及内容创作者打造的无压缩 WAV 音频。",
        "tagline": "临床声音疗愈、自然音景与无压缩 WAV 音频",
        "bio": "专为缓解耳鸣、深度睡眠、高度专注及媒体制作而设计的精准频率与无缝无损循环音频。",
        "badges": [
            "🎧 无压缩 WAV 音频",
            "🛡️ 安全结账 (Gumroad / Google)",
            "📜 免版税商用许可"
        ],
        "social": "直达入口与官方频道",
        "copy": "© 2026 VolpSound Audio. 保留所有权利。",
        "utilsLabel": "免费网页工具与计算器",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 订阅频道与日常音频工具",
            "🛒 Gumroad 官方商店与 WAV 音频包（直接下载）",
            "🎵 音乐流媒体平台"
        ],
        "ytMainTitle": "在 YouTube 上订阅 VolpSound",
        "ytMainDesc": "畅享 11 小时声音疗愈、黑屏助眠循环、耳鸣掩蔽及深度专注频率。",
        "appTitle": "VolpSound 音频生成器 (Android 应用)",
        "appDesc": "通过 Google Play 在手机上自定义生成疗愈频率、颜色噪音和环境音景。",
        "storeTitle": "浏览 Gumroad 完整 WAV 商店",
        "storeDesc": "在官方 Gumroad 商店查看所有无压缩 WAV 音频包与授权选项。",
        "spDesc": "在 Spotify 上持续收听我们的音景与放松曲目。",
        "amDesc": "直接在 Apple Music 上享受高品质 VolpSound 音频。",
        "ytmDesc": "在 YouTube / YouTube Music 收听官方曲目与加长循环。",
        "storeTag": "完整商店",
        "listen": "收听",
        "subscribe": "订阅",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "覆盖 4.0 kHz – 12.0 kHz 的 3 分 30 秒陷波滤波音频，用于针对性耳鸣掩蔽与缓解。",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "针对 11.5 kHz 与 12.0 kHz 高频耳鸣设计的陷波音频包。",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "3.5 分钟无缝环境与助眠音轨，非常适合视频剪辑、播客和放松。",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "专为系统性耳鸣声音疗愈打造的临床陷波噪音合集。",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "包含环境音景、助眠音频及颜色噪音循环的无压缩 WAV 终极合集。",
        "tUltimate": "$12 USD"
    },
    "sv": {
        "pageTitle": "VolpSound | Ljudterapi, WAV-ljud & Officiell App",
        "metaDesc": "Okomprimerat WAV-ljud för tinnituslindring, djup sömn, fokus och innehållsskapare.",
        "tagline": "Klinisk Ljudterapi, Ljudlandskap & Okomprimerat WAV-ljud",
        "bio": "Precisionsfrekvenser och sömlösa okomprimerade loopar skapade för tinnituslindring, djup sömn, fokus och medieproduktion.",
        "badges": [
            "🎧 Okomprimerat WAV-ljud",
            "🛡️ Säker Betalning (Gumroad / Google)",
            "📜 Royaltyfri Licens"
        ],
        "social": "Direktåtkomst & officiella kanaler",
        "copy": "© 2026 VolpSound Audio. Alla rättigheter förbehållna.",
        "utilsLabel": "Gratis Webbverktyg & Kalkylatorer",
        "utilsUrl": "https://volpcsinfo.github.io/utilsvolpsound/?utm_source=volpsoundm&utm_medium=hub&utm_campaign=cross_link",
        "sec": [
            "🚀 Prenumerera & Dagligt Ljudverktyg",
            "🛒 Officiell Gumroad-butik & WAV-paket (Direktnedladdning)",
            "🎵 Musikstreamingtjänster"
        ],
        "ytMainTitle": "Prenumerera på VolpSound på YouTube",
        "ytMainDesc": "11-timmars ljudterapisessioner, sömnloopar med svart skärm, tinnitusmaskering och djupfokusfrekvenser.",
        "appTitle": "VolpSound Ljudgenerator (Android-app)",
        "appDesc": "Skapa anpassade terapeutiska frekvenser, färgbrus och ljudlandskap direkt i mobilen via Google Play.",
        "storeTitle": "Utforska hela WAV-butiken på Gumroad",
        "storeDesc": "Bläddra bland alla okomprimerade WAV-paket och licensalternativ i vår officiella Gumroad-butik.",
        "spDesc": "Streama våra ljudlandskap och avslappningsspår utan avbrott på Spotify.",
        "amDesc": "Njut av högkvalitativt VolpSound-ljud direkt på Apple Music.",
        "ytmDesc": "Lyssna på officiella spår och förlängda loopar på YouTube / YouTube Music.",
        "storeTag": "Hela Butiken",
        "listen": "Lyssna",
        "subscribe": "Prenumerera",
        "pNotchExt": "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        "dNotchExt": "Förlängda 3:30 notch-filtrerade spår mellan 4,0 kHz och 12,0 kHz för riktad tinnitusmaskering.",
        "tNotchExt": "$16 USD",
        "pHighFreq": "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        "dHighFreq": "Högfrekvent notch-paket riktat mot pipande toner vid 11,5 kHz och 12,0 kHz.",
        "tHighFreq": "$12 USD",
        "pExtAmbient": "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        "dExtAmbient": "Sömlösa ambient- och sömnspår på 3,5 minuter, perfekta för videoredigering, poddar och avkoppling.",
        "tExtAmbient": "$16 USD",
        "pClinical": "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        "dClinical": "Omfattande kliniskt notch-bruspaket utvecklat för strukturerad tinnitusljudterapi.",
        "tClinical": "$19 USD",
        "pUltimate": "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        "dUltimate": "Komplett samling av ambientljud, sömnljud och färgbrusloopar i okomprimerat WAV.",
        "tUltimate": "$12 USD"
    }
}

apply_products(T, URLS)

def build_categories(t):
    return [
        {
            "titulo": t["sec"][0],
            "items": [
                {"titulo": t["ytMainTitle"], "desc": t["ytMainDesc"], "url": URLS["youtubeSub"], "tag": t["subscribe"], "icon": "📺", "featured": True},
                {"titulo": t["appTitle"], "desc": t["appDesc"], "url": URLS["app"], "tag": "Google Play", "icon": "🎛️", "featured": True},
            ],
        },
        {
            "titulo": t["sec"][1],
            "items": [
                {"titulo": t["storeTitle"], "desc": t["storeDesc"], "url": URLS["gumroadStore"], "tag": t["storeTag"], "icon": "🛍️", "featured": True},
            ] + [
                {"titulo": t["p" + k], "desc": t["d" + k], "url": URLS["g" + k], "tag": t["t" + k], "icon": PRODUCTS[k][3], "featured": k == "Free"}
                for k in PRODUCTS
            ],
        },
        {
            "titulo": t["sec"][2],
            "items": [
                {"titulo": "Apple Music", "desc": t["amDesc"], "url": URLS["apple"], "tag": t["listen"], "icon": "🍎"},
                {"titulo": "Spotify", "desc": t["spDesc"], "url": URLS["spotify"], "tag": t["listen"], "icon": "🟢"},
                {"titulo": "YouTube / YouTube Music", "desc": t["ytmDesc"], "url": URLS["youtubeSub"], "tag": t["subscribe"], "icon": "🎶"},
            ],
        },
    ]

def hreflang_tags():
    lines = []
    for code, _, subpath in LANGS:
        url = f"{BASE_URL}/{subpath}"
        lines.append(f'    <link rel="alternate" hreflang="{code}" href="{url}">')
    lines.append(f'    <link rel="alternate" hreflang="x-default" href="{BASE_URL}/">')
    return "\n".join(lines)


# Redirección automática por idioma del dispositivo (solo en la raíz /VolpSoundM/)
AUTO_LANG_SCRIPT = """<script>
    (function () {
        try {
            var supported = %s;
            if (/bot|crawl|spider|slurp|lighthouse|facebookexternalhit|preview/i.test(navigator.userAgent)) return;
            var target = null;
            var saved = null;
            try { saved = localStorage.getItem("volpsound_lang"); } catch (e) {}
            if (saved) {
                // El usuario ya eligió idioma manualmente: se respeta (incluido inglés)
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
    </script>
    """

def render_page(lang_code, subpath):
    t = T[lang_code]
    prefix = "" if subpath == "" else "../"
    canonical = f"{BASE_URL}/{subpath}"
    dir_attr = ' dir="rtl"' if lang_code == "ar" else ""
    auto_lang = (AUTO_LANG_SCRIPT % json.dumps([c for c, _, sp in LANGS if sp])) if subpath == "" else ""

    options_html = []
    for code, label, target_sub in LANGS:
        rel_href = f"{prefix}{target_sub}" if target_sub else (prefix if prefix else "./")
        sel = " selected" if code == lang_code else ""
        options_html.append(f'                <option value="{rel_href}" data-lang="{code}"{sel}>{label}</option>')

    lang_pills = []
    for code, label, target_sub in LANGS:
        rel_href = f"{prefix}{target_sub}" if target_sub else (prefix if prefix else "./")
        active_cls = " active" if code == lang_code else ""
        lang_pills.append(f'<a href="{rel_href}" hreflang="{code}" class="lang-pill{active_cls}">{label}</a>')

    badges_html = "\n                ".join(f'<span class="badge">{html.escape(b)}</span>' for b in t["badges"])

    sections_html = []
    for cat in build_categories(t):
        cards = []
        for it in cat["items"]:
            feat_cls = " featured" if it.get("featured") else ""
            cards.append(f"""                <a class="link-card{feat_cls}" href="{html.escape(home_utm(it['url'], lang_code))}" target="_blank" rel="noopener noreferrer">
                    <div class="card-icon">{it['icon']}</div>
                    <div class="card-content">
                        <div class="card-header">
                            <span class="card-title">{html.escape(it['titulo'])}</span>
                            <span class="card-tag">{html.escape(it['tag'])}</span>
                        </div>
                        <p class="card-desc">{html.escape(it['desc'])}</p>
                    </div>
                </a>""")
        sections_html.append(f"""        <section class="category-section">
            <h2 class="category-title">{html.escape(cat['titulo'])}</h2>
            <div class="cards-grid">
{chr(10).join(cards)}
            </div>
        </section>""")

    if lang_code in GUIDE_LANGS:
        sections_html.append(render_home_guides(lang_code))

    socials = [
        ("YouTube", URLS["youtubeSub"]),
        ("Gumroad", home_utm(URLS["gumroadStore"], lang_code, "social")),
        ("VolpSound Hub", hub_url(lang_code, "gumroad", "social")),
        ("App Android", URLS["app"]),
        ("Apple Music", URLS["apple"]),
        ("Spotify", URLS["spotify"]),
        (t["utilsLabel"], t["utilsUrl"]),
    ]
    social_btns = "\n                ".join(
        f'<a class="social-btn" href="{html.escape(u)}" target="_blank" rel="noopener noreferrer">{html.escape(n)}</a>'
        for n, u in socials
    )

    json_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "name": "VolpSound",
                "url": canonical,
                "logo": f"{BASE_URL}/IMG-20260215-WA0001(1).jpg",
                "sameAs": [
                    URLS["youtubeSub"],
                    URLS["gumroadStore"],
                    URLS["spotify"],
                    URLS["apple"],
                    URLS["app"],
                    f"{UTILS_BASE}/",
                    f"{HUB_BASE}/"
                ]
            },
            {
                "@type": "WebPage",
                "name": t["pageTitle"],
                "description": t["metaDesc"],
                "url": canonical,
                "inLanguage": lang_code
            }
        ]
    }, ensure_ascii=False, indent=2)

    return f"""<!DOCTYPE html>
<html lang="{lang_code}"{dir_attr}>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{html.escape(t['pageTitle'])}</title>
    <meta name="description" content="{html.escape(t['metaDesc'])}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
{hreflang_tags()}
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="VolpSound">
    <meta property="og:title" content="{html.escape(t['pageTitle'])}">
    <meta property="og:description" content="{html.escape(t['metaDesc'])}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{BASE_URL}/IMG-20260215-WA0001(1).jpg">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{html.escape(t['pageTitle'])}">
    <meta name="twitter:description" content="{html.escape(t['metaDesc'])}">
    <meta name="twitter:image" content="{BASE_URL}/IMG-20260215-WA0001(1).jpg">
    <link rel="icon" type="image/jpeg" href="{prefix}IMG-20260215-WA0001(1).jpg">
    <link rel="shortcut icon" type="image/jpeg" href="{prefix}IMG-20260215-WA0001(1).jpg">
    <link rel="apple-touch-icon" href="{prefix}IMG-20260215-WA0001(1).jpg">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    {auto_lang}<link rel="stylesheet" href="{prefix}style.css">
    <script type="application/ld+json">
{json_ld}
    </script>
</head>
<body>
    <div class="background-glow"></div>

    <main class="container">
        <div class="lang-bar">
            <select id="language-selector" aria-label="Select Language">
{chr(10).join(options_html)}
            </select>
        </div>

        <header class="profile-header">
            <div class="avatar-ring">
                <img src="{prefix}IMG-20260215-WA0001(1).jpg" alt="VolpSound" style="width:100%; height:100%; border-radius:50%; object-fit:cover;">
            </div>
            <div class="title-wrapper">
                <h1>VolpSound</h1>
                <span class="verified-badge" title="Verified Official Brand">✓</span>
            </div>
            <p class="tagline" id="ui-tagline">{html.escape(t['tagline'])}</p>
            <p class="bio" id="ui-bio">{html.escape(t['bio'])}</p>

            <div class="trust-badges" id="trust-badges-container">
                {badges_html}
            </div>
        </header>

        <div id="links-container">
{chr(10).join(sections_html)}
        </div>

        <footer class="social-footer">
            <p class="social-title" id="ui-social-title">{html.escape(t['social'])}</p>
            <div id="social-container" class="social-links">
                {social_btns}
            </div>
            <nav class="lang-footer-nav" aria-label="Languages">
                {' '.join(lang_pills)}
            </nav>
            <p class="home-disclaimer">{html.escape(DISC.get(lang_code, DISC["en"]))}</p>
            <p class="copyright" id="ui-copyright">{html.escape(t['copy'])}</p>
        </footer>
    </main>

    <script src="{prefix}links.js"></script>
</body>
</html>
"""


# ───────────────────────── GUÍAS (artículos SEO) ─────────────────────────
def guide_lang_sub(code):
    return next(sp for c, _, sp in LANGS if c == code)

def guide_url(code, slug):
    return f"{BASE_URL}/{guide_lang_sub(code)}guides/{slug}/"

def guide_utm(url, slug, code, medium="guide"):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=volpsoundm&utm_medium={medium}&utm_campaign={GUIDE_META[slug]['utm']}_{code}"

def render_home_guides(lang_code):
    ui = GUIDE_UI[lang_code]
    cards = []
    for slug in GUIDE_SLUGS:
        g = GUIDES[lang_code][slug]
        cards.append(f"""                <a class="link-card" href="guides/{slug}/">
                    <div class="card-icon">📖</div>
                    <div class="card-content">
                        <div class="card-header">
                            <span class="card-title">{html.escape(g['h1'])}</span>
                            <span class="card-tag">{html.escape(ui['read'])}</span>
                        </div>
                        <p class="card-desc">{html.escape(g['desc'])}</p>
                    </div>
                </a>""")
    return f"""        <section class="category-section">
            <h2 class="category-title">{html.escape(ui['homeSec'])}</h2>
            <div class="cards-grid">
{chr(10).join(cards)}
            </div>
        </section>"""

def guide_hreflang(slug):
    lines = [f'    <link rel="alternate" hreflang="{c}" href="{guide_url(c, slug)}">' for c in GUIDE_LANGS]
    lines.append(f'    <link rel="alternate" hreflang="x-default" href="{guide_url("en", slug)}">')
    return "\n".join(lines)

def render_guide(lang_code, slug):
    sub = guide_lang_sub(lang_code)
    prefix = "../../" if sub == "" else "../../../"
    g = GUIDES[lang_code][slug]
    ui = GUIDE_UI[lang_code]
    meta = GUIDE_META[slug]
    t = T[lang_code]
    canonical = guide_url(lang_code, slug)
    img = f"{BASE_URL}/IMG-20260215-WA0001(1).jpg"
    e = html.escape

    body = [f"<p class=\"lead\">{e(g['intro'])}</p>"]
    for h2, paras, bullets in g["secs"]:
        body.append(f"<h2>{e(h2)}</h2>")
        body.extend(f"<p>{e(p)}</p>" for p in paras)
        if bullets:
            body.append("<ul>" + "".join(f"<li>{e(b)}</li>" for b in bullets) + "</ul>")
    body_html = "\n            ".join(body)

    apple = guide_utm(URLS["apple"], slug, lang_code)
    gum = guide_utm(URLS[meta["gum"]], slug, lang_code)
    free = guide_utm(URLS["gFree"], slug, lang_code, medium="guide_free")
    yt = guide_utm(URLS["youtubeSub"], slug, lang_code)
    hub = guide_utm(f"{BASE_URL}/{sub}", slug, lang_code)

    lang_links = " ".join(
        f'<a class="lang-pill{" active" if c == lang_code else ""}" hreflang="{c}" href="{prefix}{guide_lang_sub(c)}guides/{slug}/">{e(lbl)}</a>'
        for c, lbl, _ in LANGS if c in GUIDE_LANGS
    )
    more = "".join(
        f'<li><a href="{prefix}{sub}guides/{s}/">{e(GUIDES[lang_code][s]["h1"])}</a></li>'
        for s in GUIDE_SLUGS if s != slug
    )

    json_ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": g["h1"],
                "description": g["desc"],
                "inLanguage": lang_code,
                "datePublished": GUIDE_DATE,
                "dateModified": GUIDE_DATE,
                "mainEntityOfPage": canonical,
                "image": img,
                "author": {"@type": "Organization", "name": "VolpSound", "url": f"{BASE_URL}/"},
                "publisher": {"@type": "Organization", "name": "VolpSound", "logo": {"@type": "ImageObject", "url": img}},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "VolpSound", "item": f"{BASE_URL}/{sub}"},
                    {"@type": "ListItem", "position": 2, "name": g["h1"], "item": canonical},
                ],
            },
        ],
    }, ensure_ascii=False, indent=2)

    return f"""<!DOCTYPE html>
<html lang="{lang_code}"{' dir="rtl"' if lang_code == "ar" else ""}>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(g['title'])}</title>
    <meta name="description" content="{e(g['desc'])}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
{guide_hreflang(slug)}
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="VolpSound">
    <meta property="og:title" content="{e(g['title'])}">
    <meta property="og:description" content="{e(g['desc'])}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{img}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{e(g['title'])}">
    <meta name="twitter:description" content="{e(g['desc'])}">
    <meta name="twitter:image" content="{img}">
    <link rel="icon" type="image/jpeg" href="{prefix}IMG-20260215-WA0001(1).jpg">
    <link rel="apple-touch-icon" href="{prefix}IMG-20260215-WA0001(1).jpg">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{prefix}style.css">
    <script type="application/ld+json">
{json_ld}
    </script>
</head>
<body>
    <div class="background-glow"></div>
    <main class="container">
        <article class="guide">
            <a class="guide-back" href="{prefix}{sub}">{e(ui['home'])}</a>
            <h1 class="guide-title">{e(g['h1'])}</h1>
            <p class="guide-meta">VolpSound · <time datetime="{GUIDE_DATE}">{e(ui['published'])}</time></p>
            {body_html}

            <aside class="guide-cta">
                <h2>{e(ui['ctaH'])}</h2>
                <p>{e(ui['ctaP'])}</p>
                <p class="guide-product"><strong>{e(t[meta['pt']])}</strong><br>{e(t[meta['pd']])}</p>
                <div class="guide-buttons">
                    <a class="guide-btn primary" href="{e(free)}" target="_blank" rel="noopener noreferrer">🎁 {e(FREE_LABEL.get(lang_code, FREE_LABEL['en']))}</a>
                    <a class="guide-btn" href="{e(gum)}" target="_blank" rel="noopener noreferrer">🛒 {e(ui['gum'])}</a>
                    <a class="guide-btn" href="{e(apple)}" target="_blank" rel="noopener noreferrer">🍎 {e(ui['apple'])}</a>
                    <a class="guide-btn" href="{e(yt)}" target="_blank" rel="noopener noreferrer">📺 {e(ui['yt'])}</a>
                    <a class="guide-btn" href="{e(hub)}">🎧 {e(ui['hub'])}</a>
                </div>
            </aside>

            <aside class="guide-disclaimer">
                <strong>{e(ui['discH'])}.</strong> {e(ui['disc'])}
            </aside>

            <nav class="guide-more" aria-label="{e(ui['more'])}">
                <h2>{e(ui['more'])}</h2>
                <ul>{more}</ul>
                <p class="guide-langs">{e(ui['readIn'])}</p>
                <div class="lang-footer-nav">{lang_links}</div>
            </nav>
        </article>
        <footer class="social-footer"><p class="copyright">{e(t['copy'])}</p></footer>
    </main>
</body>
</html>
"""

def build_guides():
    count = 0
    for code in GUIDE_LANGS:
        sub = guide_lang_sub(code)
        for slug in GUIDE_SLUGS:
            out_dir = os.path.join(sub, "guides", slug) if sub else os.path.join("guides", slug)
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
                f.write(render_guide(code, slug))
            count += 1
    return count

def guide_sitemap_entries():
    out = []
    for slug in GUIDE_SLUGS:
        alts = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{c}" href="{guide_url(c, slug)}"/>' for c in GUIDE_LANGS
        ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{guide_url("en", slug)}"/>'
        for code in GUIDE_LANGS:
            out.append(f"""  <url>
    <loc>{guide_url(code, slug)}</loc>
{alts}
    <lastmod>{GUIDE_DATE}</lastmod>
    <priority>0.8</priority>
  </url>""")
    return out

def build_sitemap():
    alt_block = []
    for code, _, subpath in LANGS:
        alt_block.append(f'    <xhtml:link rel="alternate" hreflang="{code}" href="{BASE_URL}/{subpath}"/>')
    alt_block.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL}/"/>')
    alts_str = "\n".join(alt_block)

    urls_xml = []
    for code, _, subpath in LANGS:
        prio = "1.0" if code == "en" else "0.9"
        urls_xml.append(f"""  <url>
    <loc>{BASE_URL}/{subpath}</loc>
{alts_str}
    <priority>{prio}</priority>
  </url>""")

    urls_xml.extend(guide_sitemap_entries())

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
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(build_sitemap())
    n_guides = build_guides()
    print(f"Regenerated all 16 language pages, {n_guides} guide pages and sitemap.xml")
