# -*- coding: utf-8 -*-
"""Catálogo de productos de Gumroad (fuente única de nombre, precio, categoría, enlace y descripción).

Para cambiar un precio o nombre edita PRODUCTS; para cambiar una descripción edita DESC.
Lenguaje no médico en los 16 idiomas, precios y recuento de pistas verificados (29-dic-2026).
"""

# clave -> (url, nombre, precio mostrado, categoria, specs_en, featured_rank)
PRODUCTS = {
    "Free":       ("https://volpsound.gumroad.com/l/free-sampler", "Free Acoustic Notch & Color Noise Starter Pack", None,       "free",    "3 extended WAVs", 1),
    "AllAccess":  ("https://volpsound.gumroad.com/l/all-access",   "All-Access Bundle: Complete WAV Library",        "$19.99",   "bundle",  "6 packs · 68 WAVs", 2),
    "NotchExt":   ("https://volpsound.gumroad.com/l/oxpgry",       "4.0–12.0 kHz Extended Acoustic Notch Pack",      "$10",      "notch",   "17 WAVs · 3m30s", 3),
    "Long":       ("https://volpsound.gumroad.com/l/uoymaj",       "1h & 3h Ambient, Rain & Color Noise Pack",       "$9",       "ambient", "5 long-form WAVs", 4),
    "Clinical":   ("https://volpsound.gumroad.com/l/bdhtq",        "4–11 kHz Acoustic Notch Loop Pack",              "$7",       "notch",   "19 loops · 60s WAV", 5),
    "ExtAmbient": ("https://volpsound.gumroad.com/l/mlkgtv",       "3.5-Min Seamless Ambient, Fan & Rain Loops",     "$5",       "ambient", "9 loops · 3m30s WAV", 6),
    "Ultimate":   ("https://volpsound.gumroad.com/l/wnuwyt",       "Color Noise & Everyday Ambient 60s Loops",       "$5",       "ambient", "12 loops · 60s WAV", 7),
    "HighFreq":   ("https://volpsound.gumroad.com/l/flkeeh",       "11.5 & 12.0 kHz High-Frequency Notch Pack",      "$4",       "notch",   "6 loops · W/G/B noise", 8),
}

# Clave -> slug de Gumroad (para cruces desde el buscador de frecuencias)
PRODUCT_SLUG = {k: v[0].rstrip("/").split("/")[-1] for k, v in PRODUCTS.items()}

# Descripciones limpias, profesionales y no médicas en los 16 idiomas
DESC = {
    "en": {
        "Free": "Try 3 extended uncompressed WAV tracks of acoustic notch and color noise at $0+ before choosing a full pack.",
        "AllAccess": "Every single pack in one download: 6 packs and 68 WAV files of acoustic notch, rain, ambient, and color noise. $40 value.",
        "NotchExt": "17 notch-filtered WAV tracks (3:30 each) covering 4.0–12.0 kHz for focused listening and sound masking.",
        "Long": "5 long-form WAV files (1 hour and 3 hours) of steady rain, ambient textures, and color noise for uninterrupted sleep or work.",
        "Clinical": "19 seamless 60-second notch-filtered WAV loops across 4–11 kHz designed for clean offline looping.",
        "ExtAmbient": "9 seamless 3.5-minute WAV loops featuring fan, rain, ambient soundscapes, and color noise for sleep, focus, or editing.",
        "Ultimate": "12 seamless 60-second WAV loops of balanced color noise and everyday acoustics for focus, rest, and media projects.",
        "HighFreq": "6 high-frequency notch WAV loops centered at 11.5 and 12.0 kHz in white, green, and blue noise.",
    },
    "es": {
        "Free": "Prueba 3 pistas WAV extendidas de filtro notch acústico y ruido de color desde $0+ antes de elegir un pack completo.",
        "AllAccess": "Los 6 packs en una sola descarga: 68 archivos WAV de notch acústico, lluvia, ambiente y ruidos de color. Valor individual: $40.",
        "NotchExt": "17 pistas WAV de 3:30 con filtro notch entre 4.0 y 12.0 kHz para enmascaramiento sonoro y escucha enfocada.",
        "Long": "5 pistas WAV largas (1 h y 3 h) de lluvia, ambiente y ruidos de color para dormir, estudiar o trabajar sin cortes.",
        "Clinical": "19 bucles WAV continuos de 60 segundos con filtro notch entre 4 y 11 kHz para reproducción offline limpia.",
        "ExtAmbient": "9 bucles WAV continuos de 3.5 minutos con ventilador, lluvia, ambiente y ruidos de color para descanso, enfoque o video.",
        "Ultimate": "12 bucles WAV continuos de 60 segundos de ruidos de color y ambientes cotidianos para enfoque, descanso y edición.",
        "HighFreq": "6 bucles WAV de alta frecuencia con muesca en 11.5 y 12.0 kHz en ruido blanco, verde y azul.",
    },
    "de": {
        "Free": "Teste 3 lange, unkomprimierte WAV-Tracks mit akustischem Notch und Farbrauschen ab $0+ vor dem Kauf.",
        "AllAccess": "Alle 6 Pakete in einem Download: 68 WAV-Dateien mit Notch, Regen, Ambient und Farbrauschen. Einzelwert: $40.",
        "NotchExt": "17 Notch-gefilterte WAV-Tracks (je 3:30) von 4,0 bis 12,0 kHz für Klangmaskierung und konzentriertes Hören.",
        "Long": "5 lange WAV-Tracks (1 h und 3 h) mit Regen, Ambient und Farbrauschen für unterbrechungsfreien Schlaf oder Fokus.",
        "Clinical": "19 nahtlose 60-Sekunden-WAV-Loops mit Notch-Filter (4–11 kHz) für sauberes Offline-Looping.",
        "ExtAmbient": "9 nahtlose 3,5-Minuten-WAV-Loops mit Ventilator, Regen, Ambient und Farbrauschen für Schlaf, Fokus und Medien.",
        "Ultimate": "12 nahtlose 60-Sekunden-WAV-Loops mit Farbrauschen und Alltags-Ambience für Fokus, Ruhe und Projekte.",
        "HighFreq": "6 Hochfrequenz-Notch-Loops bei 11,5 und 12,0 kHz in weißem, grünem und blauem Rauschen.",
    },
    "fr": {
        "Free": "Essayez 3 longues pistes WAV non compressées de notch acoustique et bruit coloré dès 0 $+ avant de choisir un pack.",
        "AllAccess": "Les 6 packs réunis en un seul téléchargement : 68 pistes WAV (notch, pluie, ambiance, bruits colorés). Valeur : 40 $.",
        "NotchExt": "17 pistes WAV de 3:30 filtrées en coupe-bande (4,0 à 12,0 kHz) pour le masquage sonore et l'écoute ciblée.",
        "Long": "5 longues pistes WAV (1 h et 3 h) de pluie, ambiance et bruits colorés pour dormir ou travailler sans coupure.",
        "Clinical": "19 boucles WAV continues de 60 s avec filtre notch (4–11 kHz) pour une lecture hors ligne fluide.",
        "ExtAmbient": "9 boucles WAV de 3,5 min (ventilateur, pluie, ambiance, bruits colorés) pour le repos, la concentration et le montage.",
        "Ultimate": "12 boucles WAV de 60 s de bruits colorés et ambiances du quotidien pour focus, détente et vidéo.",
        "HighFreq": "6 boucles WAV haute fréquence centrées sur 11,5 et 12,0 kHz en bruit blanc, vert et bleu.",
    },
    "it": {
        "Free": "Prova 3 tracce WAV estese non compresse con notch acustico e rumore colorato da $0+ prima di scegliere un pack.",
        "AllAccess": "Tutti e 6 i pack in un unico download: 68 file WAV tra notch, pioggia, ambient e rumori colorati. Valore: $40.",
        "NotchExt": "17 tracce WAV da 3:30 con filtro notch tra 4,0 e 12,0 kHz per mascheramento sonoro e ascolto mirato.",
        "Long": "5 tracce WAV lunghe (1 h e 3 h) di pioggia, ambient e rumori colorati per sonno e studio senza interruzioni.",
        "Clinical": "19 loop WAV continui da 60 secondi con filtro notch (4–11 kHz) per riproduzione offline fluida.",
        "ExtAmbient": "9 loop WAV continui da 3,5 min con ventilatore, pioggia, ambient e rumori colorati per relax, focus e video.",
        "Ultimate": "12 loop WAV continui da 60 s di rumori colorati e atmosfere quotidiane per concentrazione e riposo.",
        "HighFreq": "6 loop WAV ad alta frequenza con notch a 11,5 e 12,0 kHz in rumore bianco, verde e blu.",
    },
    "pt": {
        "Free": "Teste 3 faixas WAV estendidas sem compressão de notch acústico e ruído colorido por $0+ antes de escolher um pacote.",
        "AllAccess": "Todos os 6 pacotes em um único download: 68 arquivos WAV de notch, chuva, ambiente e ruídos coloridos. Valor: $40.",
        "NotchExt": "17 faixas WAV de 3:30 com filtro notch entre 4,0 e 12,0 kHz para mascaramento sonoro e escuta focada.",
        "Long": "5 faixas WAV longas (1 h e 3 h) de chuva, ambiente e ruídos coloridos para sono ou foco sem cortes.",
        "Clinical": "19 loops WAV contínuos de 60 s com filtro notch (4–11 kHz) para reprodução offline limpa.",
        "ExtAmbient": "9 loops WAV contínuos de 3,5 min com ventilador, chuva, ambiente e ruídos coloridos para descanso, foco e vídeo.",
        "Ultimate": "12 loops WAV contínuos de 60 s de ruídos coloridos e ambientes cotidianos para foco e relaxamento.",
        "HighFreq": "6 loops WAV de alta frequência com notch em 11,5 e 12,0 kHz em ruído branco, verde e azul.",
    },
    "ja": {
        "Free": "購入前にアコースティックノッチとカラーノイズの非圧縮WAV 3トラックを $0+ でお試しいただけます。",
        "AllAccess": "全6パック・68本のWAVをひとつに収録（ノッチ・雨音・アンビエント・カラーノイズ）。単品合計 $40 相当。",
        "NotchExt": "4.0〜12.0 kHz をカバーする3分30秒のノッチ加工WAV 17トラック。集中・マスキングリスニングに。",
        "Long": "雨音・アンビエント・カラーノイズの1時間・3時間長尺WAV 5本。睡眠や作業の連続再生に最適。",
        "Clinical": "4〜11 kHz をカバーする継ぎ目なし60秒ノッチWAVループ 19本。オフライン再生向け。",
        "ExtAmbient": "ファン・雨音・アンビエント・カラーノイズの3.5分シームレスWAVループ 9本。睡眠・作業・動画制作に。",
        "Ultimate": "カラーノイズと日常アンビエンスの60秒シームレスWAVループ 12本。集中・リラックス・制作向け。",
        "HighFreq": "11.5 kHz と 12.0 kHz にノッチを設けた高音域WAVループ 6本（ホワイト・グリーン・ブルーノイズ）。",
    },
    "ko": {
        "Free": "전체 팩을 고르기 전에 어쿠스틱 노치와 컬러 노이즈 무압축 WAV 3트랙을 $0+ 로 먼저 체험해 보세요.",
        "AllAccess": "6개 팩, 총 68개 WAV 파일 한 번에 다운로드(노치·빗소리·앰비언트·컬러 노이즈). 개별 구매 시 $40 상당.",
        "NotchExt": "4.0~12.0 kHz 대역의 3분 30초 노치 필터 WAV 트랙 17개. 사운드 마스킹 및 집중 청취용.",
        "Long": "빗소리·앰비언트·컬러 노이즈의 1시간·3시간 장편 WAV 5트랙. 끊김 없는 수면 및 작업용.",
        "Clinical": "4~11 kHz 노치 필터가 적용된 끊김 없는 60초 WAV 루프 19개. 오프라인 반복 재생에 적합.",
        "ExtAmbient": "선풍기·빗소리·앰비언트·컬러 노이즈의 3.5분 심리스 WAV 루프 9개. 수면·집중·영상 제작용.",
        "Ultimate": "컬러 노이즈와 일상 앰비언스의 60초 심리스 WAV 루프 12개. 집중·휴식·콘텐츠 제작용.",
        "HighFreq": "11.5 및 12.0 kHz에 노치를 적용한 고주파 WAV 루프 6개(화이트·그린·블루 노이즈).",
    },
    "ar": {
        "Free": "جرّب 3 مقاطع WAV غير مضغوطة من النوتش الصوتي والضوضاء الملونة بسعر $0+ قبل اختيار الحزمة الكاملة.",
        "AllAccess": "جميع الحزم الست في تنزيل واحد: 68 ملف WAV للنوتش والمطر والأجواء والضوضاء الملونة. القيمة الفردية: $40.",
        "NotchExt": "17 مقطع WAV مدة كل منها 3:30 بمرشح نوتش بين 4.0 و12.0 كيلوهرتز لإخفاء الصوت والتركيز.",
        "Long": "5 مقاطع WAV طويلة (ساعة و3 ساعات) من المطر والأجواء والضوضاء الملونة للنوم أو العمل بدون انقطاع.",
        "Clinical": "19 حلقة WAV متصلة مدة 60 ثانية بمرشح نوتش بين 4 و11 كيلوهرتز للتشغيل دون اتصال.",
        "ExtAmbient": "9 حلقات WAV متصلة مدة 3.5 دقائق للمروحة والمطر والأجواء والضوضاء الملونة للراحة والمونتاج.",
        "Ultimate": "12 حلقة WAV متصلة مدة 60 ثانية للضوضاء الملونة والأجواء اليومية للتركيز والهدوء.",
        "HighFreq": "6 حلقات WAV عالية التردد عند 11.5 و12.0 كيلوهرتز بالضوضاء البيضاء والخضراء والزرقاء.",
    },
    "tr": {
        "Free": "Tam paket seçmeden önce akustik notch ve renkli gürültü içeren 3 uzun WAV parçayı $0+ ile deneyin.",
        "AllAccess": "6 paketin tamamı tek indirmede: 68 WAV dosyası (notch, yağmur, ambiyans, renkli gürültü). Tekil değer: $40.",
        "NotchExt": "Ses maskeleme ve odaklanmış dinleme için 4,0–12,0 kHz aralığında 17 adet 3:30 notch WAV parça.",
        "Long": "Kesintisiz uyku veya çalışma için yağmur, ambiyans ve renkli gürültüden 1 ve 3 saatlik 5 uzun WAV.",
        "Clinical": "Temiz çevrimdışı döngü için 4–11 kHz aralığında kesintisiz 60 saniyelik 19 notch WAV döngü.",
        "ExtAmbient": "Uyku, odaklanma ve video için vantilatör, yağmur ve ambiyans içeren 3,5 dakikalık 9 kesintisiz döngü.",
        "Ultimate": "Odaklanma, dinlenme ve medya projeleri için renkli gürültüden 60 saniyelik 12 kesintisiz WAV döngü.",
        "HighFreq": "11,5 ve 12,0 kHz merkezli beyaz, yeşil ve mavi gürültüde 6 yüksek frekanslı notch WAV döngü.",
    },
    "ru": {
        "Free": "Попробуйте 3 длинных несжатых WAV-трека с нотч-фильтром и цветным шумом за $0+ перед покупкой полного набора.",
        "AllAccess": "Все 6 паков одним архивом: 68 WAV-файлов (нотч, дождь, эмбиент, цветные шумы). Цена по отдельности: $40.",
        "NotchExt": "17 WAV-треков по 3:30 с режекторным фильтром 4,0–12,0 кГц для звукового маскирования и фокусировки.",
        "Long": "5 длинных WAV-файлов (1 ч и 3 ч) дождя, эмбиента и цветного шума для непрерывного сна и работы.",
        "Clinical": "19 бесшовных 60-секундных WAV-лупов с нотч-фильтром 4–11 кГц для офлайн-воспроизведения.",
        "ExtAmbient": "9 бесшовных 3,5-минутных WAV-лупов (вентилятор, дождь, эмбиент) для сна, фокуса и видеомонтажа.",
        "Ultimate": "12 бесшовных 60-секундных WAV-лупов цветного шума и повседневного эмбиента для отдыха и проектов.",
        "HighFreq": "6 высокочастотных нотч-лупов на 11,5 и 12,0 кГц в белом, зелёном и синем шуме.",
    },
    "nl": {
        "Free": "Probeer 3 uitgebreide ongecomprimeerde WAV-tracks met notch en kleurruis vanaf $0+ voordat je een pakket kiest.",
        "AllAccess": "Alle 6 pakketten in één download: 68 WAV-bestanden (notch, regen, ambient, kleurruis). Losse waarde: $40.",
        "NotchExt": "17 notch-gefilterde WAV-tracks (3:30) van 4,0 tot 12,0 kHz voor geluidsmaskering en geconcentreerd luisteren.",
        "Long": "5 lange WAV-tracks (1 uur en 3 uur) regen, ambient en kleurruis voor ononderbroken slaap of focus.",
        "Clinical": "19 naadloze 60-seconden WAV-loops met notchfilter (4–11 kHz) voor strakke offline loops.",
        "ExtAmbient": "9 naadloze 3,5-minuten WAV-loops met ventilator, regen en ambient voor slaap, focus en video.",
        "Ultimate": "12 naadloze 60-seconden WAV-loops met kleurruis en alledaags geluid voor concentratie en rust.",
        "HighFreq": "6 hoogfrequente notch-loops rond 11,5 en 12,0 kHz in witte, groene en blauwe ruis.",
    },
    "el": {
        "Free": "Δοκιμάστε 3 εκτεταμένα ασυμπίεστα κομμάτια WAV με notch και έγχρωμο θόρυβο από $0+ πριν επιλέξετε πακέτο.",
        "AllAccess": "Και τα 6 πακέτα σε μία λήψη: 68 αρχεία WAV (notch, βροχή, ambient, έγχρωμος θόρυβος). Αξία μεμονωμένα: $40.",
        "NotchExt": "17 κομμάτια WAV διάρκειας 3:30 με φίλτρο notch 4,0–12,0 kHz για ηχητική συγκάλυψη και εστίαση.",
        "Long": "5 μεγάλα αρχεία WAV (1 και 3 ώρες) με βροχή, ambient και έγχρωμο θόρυβο για αδιάκοπο ύπνο ή εργασία.",
        "Clinical": "19 αδιάκοπα loops WAV των 60 δευτερολέπτων (4–11 kHz) για καθαρή offline αναπαραγωγή.",
        "ExtAmbient": "9 αδιάκοπα loops WAV των 3,5 λεπτών με ανεμιστήρα, βροχή και ambient για ύπνο, εστίαση και βίντεο.",
        "Ultimate": "12 αδιάκοπα loops WAV των 60 δευτερολέπτων για συγκέντρωση, ξεκούραση και δημιουργικά έργα.",
        "HighFreq": "6 loops WAV υψηλής συχνότητας στα 11,5 και 12,0 kHz σε λευκό, πράσινο και μπλε θόρυβο.",
    },
    "hi": {
        "Free": "पूरा पैक चुनने से पहले $0+ में एकॉस्टिक नॉच और कलर नॉइज़ के 3 अनकंप्रेस्ड WAV ट्रैक आज़माएँ।",
        "AllAccess": "सभी 6 पैक एक ही डाउनलोड में: 68 WAV फ़ाइलें (नॉच, बारिश, एम्बिएंट और कलर नॉइज़)। अलग से मूल्य: $40।",
        "NotchExt": "साउंड मास्किंग और फ़ोकस्ड सुनने के लिए 4.0–12.0 kHz के 17 नॉच-फ़िल्टर WAV ट्रैक (3:30 प्रत्येक)।",
        "Long": "बिना रुकावट नींद या काम के लिए बारिश, एम्बिएंट और कलर नॉइज़ के 1 और 3 घंटे के 5 लंबे WAV।",
        "Clinical": "साफ़ ऑफ़लाइन लूपिंग के लिए 4–11 kHz के 19 सीमलेस 60-सेकंड नॉच WAV लूप।",
        "ExtAmbient": "नींद, फ़ोकस और वीडियो के लिए पंखा, बारिश और एम्बिएंट के 9 सीमलेस 3.5-मिनट WAV लूप।",
        "Ultimate": "एकाग्रता, आराम और मीडिया प्रोजेक्ट के लिए कलर नॉइज़ के 12 सीमलेस 60-सेकंड WAV लूप।",
        "HighFreq": "11.5 और 12.0 kHz पर केंद्रित व्हाइट, ग्रीन और ब्लू नॉइज़ में 6 हाई-फ़्रीक्वेंसी नॉच लूप।",
    },
    "zh": {
        "Free": "选购完整套装前，可先以 $0+ 试用 3 条无压缩声学陷波与彩色噪音加长 WAV 音轨。",
        "AllAccess": "一次打包全部 6 套资源：共 68 条 WAV（陷波、雨声、氛围与彩色噪音），单买合计价值 $40。",
        "NotchExt": "17 条覆盖 4.0–12.0 kHz 的 3 分 30 秒陷波滤波 WAV 音轨，适合声音遮蔽与专注聆听。",
        "Long": "5 条 1 小时与 3 小时超长 WAV（雨声、氛围与彩色噪音），适合整夜睡眠或长时专注。",
        "Clinical": "19 条覆盖 4–11 kHz 的 60 秒无缝陷波 WAV 循环，支持干净的离线循环播放。",
        "ExtAmbient": "9 条 3.5 分钟无缝 WAV 循环（风扇、雨声、环境音），适合助眠、专注与视频剪辑。",
        "Ultimate": "12 条 60 秒彩色噪音与日常环境音无缝循环，适合工作专注、放松与内容创作。",
        "HighFreq": "6 条针对 11.5 与 12.0 kHz 高频段的陷波 WAV 循环（白、绿、蓝噪音）。",
    },
    "sv": {
        "Free": "Prova 3 långa okomprimerade WAV-spår med akustisk notch och färgat brus från $0+ innan du väljer paket.",
        "AllAccess": "Alla 6 paket i en nedladdning: 68 WAV-filer (notch, regn, ambient och färgat brus). Enskilt värde: $40.",
        "NotchExt": "17 notch-filtrerade WAV-spår (3:30) över 4,0–12,0 kHz för ljudmaskering och fokuserat lyssnande.",
        "Long": "5 långa WAV-spår (1 h och 3 h) med regn, ambient och färgat brus för oavbruten sömn eller fokus.",
        "Clinical": "19 sömlösa 60-sekunders WAV-loopar (4–11 kHz) för ren offline-looping.",
        "ExtAmbient": "9 sömlösa 3,5-minuters WAV-loopar med fläkt, regn och ambient för sömn, fokus och video.",
        "Ultimate": "12 sömlösa 60-sekunders WAV-loopar med färgat brus och vardagsljud för fokus och vila.",
        "HighFreq": "6 högfrekventa notch-loopar vid 11,5 och 12,0 kHz i vitt, grönt och blått brus.",
    },
}

FREE_TAG = {
    'en': '$0+ Free', 'es': '$0+ Gratis', 'de': '$0+ Gratis', 'fr': '$0+ Gratuit',
    'it': '$0+ Gratis', 'pt': '$0+ Grátis', 'ja': '$0+ 無料', 'ko': '$0+ 무료',
    'ar': '$0+ مجاني', 'tr': '$0+ Ücretsiz', 'ru': '$0+ Бесплатно', 'nl': '$0+ Gratis',
    'el': '$0+ Δωρεάν', 'hi': '$0+ मुफ़्त', 'zh': '$0+ 免费', 'sv': '$0+ Gratis'
}


def apply_products(T, URLS):
    """Sincroniza catálogo Gumroad (URL, título, precio, descripción) en los 16 idiomas."""
    for key, (url, title, tag, _cat, _spec, _rank) in PRODUCTS.items():
        URLS["g" + key] = url
    for lang, tdict in T.items():
        d = DESC.get(lang, DESC["en"])
        for key, (_url, title, tag, _cat, _spec, _rank) in PRODUCTS.items():
            tdict["p" + key] = title
            tdict["t" + key] = f"{tag} USD" if tag else FREE_TAG.get(lang, FREE_TAG["en"])
            if key in d:
                tdict["d" + key] = d[key]
            elif ("d" + key) not in tdict:
                tdict["d" + key] = DESC["en"][key]
