# -*- coding: utf-8 -*-
"""Catálogo de productos de Gumroad (fuente única de nombre, precio, enlace y descripción).

Para cambiar un precio o nombre edita PRODUCTS; para cambiar una descripción edita DESC.
Los nombres y precios son iguales en todos los idiomas (como en Gumroad).
Orden = orden en que aparecen en la página de inicio.
"""

# clave -> (url, nombre, precio mostrado, icono)
PRODUCTS = {
    "Free":       ("https://volpsound.gumroad.com/l/free-sampler", "VolpSound Free Acoustic Notch & Color Noise Starter Pack (3 Extended WAVs)", None, "🎁"),
    "AllAccess":  ("https://volpsound.gumroad.com/l/all-access", "VolpSound All-Access Bundle: Complete Acoustic Notch & Ambient WAV Library (6 Packs • 68 Tracks)", "$19.99 USD", "🎁"),
    "NotchExt":   ("https://volpsound.gumroad.com/l/oxpgry", "VolpSound 4.0–12.0 kHz Extended Acoustic Notch Pack (17 WAV Tracks • 3m30s)", "$10 USD", "🎚️"),
    "HighFreq":   ("https://volpsound.gumroad.com/l/flkeeh", "VolpSound 11.5 & 12.0 kHz High-Frequency Acoustic Notch Pack (6 WAV Loops • White, Green & Blue Noise)", "$4 USD", "🔔"),
    "Clinical":   ("https://volpsound.gumroad.com/l/bdhtq", "VolpSound 4–11 kHz Acoustic Notch Loop Pack (19 Seamless 60s WAVs)", "$7 USD", "🔁"),
    "Long":       ("https://volpsound.gumroad.com/l/uoymaj", "VolpSound 1h & 3h Ambient, Rain & Color Noise WAV Pack (5 Long-Form Tracks)", "$9 USD", "🌧️"),
    "ExtAmbient": ("https://volpsound.gumroad.com/l/mlkgtv", "VolpSound 3.5-Min Seamless Ambient, Fan, Rain & Color Noise WAV Pack (9 Loops)", "$5 USD", "🎬"),
    "Ultimate":   ("https://volpsound.gumroad.com/l/wnuwyt", "VolpSound Color Noise & Everyday Ambient 60s Loop Pack (12 Seamless WAVs)", "$5 USD", "🌙"),
}

# Descripciones por idioma (BabySleep conserva la descripción original de build_seo.py)
DESC = {
 "en": {
  "Free": 'Free starter pack with 3 extended WAV tracks of acoustic notch and color noise, to try the sound before choosing a pack.',
  "NotchExt": "17 notch-filtered WAV tracks of 3:30 across 4.0–12.0 kHz for tinnitus masking and sound-therapy listening.",
  "HighFreq": "6 WAV loops with notches at 11.5 and 12.0 kHz, in white, green and blue noise, for high-pitched tinnitus.",
  "Clinical": "19 seamless 60-second notch-filtered WAV loops covering 4–11 kHz for masking and sound-therapy listening.",
  "Long": "5 long-form WAV tracks (1 and 3 hours) of ambient, rain and color noise for sleep, study and background listening.",
  "ExtAmbient": "9 seamless 3.5-minute WAV loops of ambient, fan, rain and color noise for sleep, focus, video and podcasts.",
  "Ultimate": "12 seamless 60-second WAV loops of color noise and everyday ambience for focus, relaxation and sleep.",
 },
 "es": {
  "Free": 'Pack gratuito con 3 pistas WAV extendidas de notch acústico y ruido de color para probar el sonido antes de elegir un pack.',
  "NotchExt": "17 pistas WAV de 3:30 con filtro notch entre 4.0 y 12.0 kHz para enmascarar el tinnitus y escuchar en terapia de sonido.",
  "HighFreq": "6 bucles WAV con muesca en 11.5 y 12.0 kHz, en ruido blanco, verde y azul, para tinnitus de tono agudo.",
  "Clinical": "19 bucles WAV sin cortes de 60 segundos con filtro notch entre 4 y 11 kHz para enmascarar y escuchar en terapia de sonido.",
  "Long": "5 pistas WAV largas (1 y 3 horas) de ambiente, lluvia y ruidos de color para dormir, estudiar y escuchar de fondo.",
  "ExtAmbient": "9 bucles WAV sin cortes de 3.5 minutos de ambiente, ventilador, lluvia y ruidos de color para dormir, concentrarte, editar video y podcasts.",
  "Ultimate": "12 bucles WAV sin cortes de 60 segundos de ruidos de color y ambientes cotidianos para concentrarte, relajarte y dormir.",
 },
 "de": {
  "Free": 'Kostenloses Starterpaket mit 3 langen WAV-Tracks aus akustischem Notch und Farbrauschen, um den Klang vor der Paketwahl zu testen.',
  "NotchExt": "17 Notch-gefilterte WAV-Tracks à 3:30 von 4,0 bis 12,0 kHz zur Tinnitus-Maskierung und für die Klangtherapie.",
  "HighFreq": "6 WAV-Loops mit Kerben bei 11,5 und 12,0 kHz in weißem, grünem und blauem Rauschen für hohen Tinnitus.",
  "Clinical": "19 nahtlose 60-Sekunden-WAV-Loops mit Notch-Filter von 4 bis 11 kHz zur Maskierung und für die Klangtherapie.",
  "Long": "5 lange WAV-Tracks (1 und 3 Stunden) mit Ambient, Regen und Farbrauschen zum Schlafen, Lernen und Hintergrundhören.",
  "ExtAmbient": "9 nahtlose 3,5-Minuten-WAV-Loops mit Ambient, Ventilator, Regen und Farbrauschen für Schlaf, Fokus, Video und Podcasts.",
  "Ultimate": "12 nahtlose 60-Sekunden-WAV-Loops mit Farbrauschen und Alltags-Ambience für Fokus, Entspannung und Schlaf.",
 },
 "fr": {
  "Free": 'Pack de démarrage gratuit avec 3 longues pistes WAV de notch acoustique et de bruit coloré pour essayer le son avant de choisir un pack.',
  "NotchExt": "17 pistes WAV de 3:30 avec filtre notch de 4,0 à 12,0 kHz pour masquer les acouphènes et écouter en thérapie sonore.",
  "HighFreq": "6 boucles WAV avec encoche à 11,5 et 12,0 kHz, en bruit blanc, vert et bleu, pour les acouphènes aigus.",
  "Clinical": "19 boucles WAV fluides de 60 secondes avec filtre notch de 4 à 11 kHz pour le masquage et la thérapie sonore.",
  "Long": "5 longues pistes WAV (1 et 3 heures) d'ambiance, de pluie et de bruits colorés pour dormir, étudier et écouter en fond.",
  "ExtAmbient": "9 boucles WAV fluides de 3,5 minutes d'ambiance, ventilateur, pluie et bruits colorés pour dormir, se concentrer, la vidéo et les podcasts.",
  "Ultimate": "12 boucles WAV fluides de 60 secondes de bruits colorés et d'ambiances du quotidien pour se concentrer, se détendre et dormir.",
 },
 "it": {
  "Free": 'Pack iniziale gratuito con 3 tracce WAV estese di notch acustico e rumore colorato per provare il suono prima di scegliere un pack.',
  "NotchExt": "17 tracce WAV da 3:30 con filtro notch tra 4,0 e 12,0 kHz per mascherare gli acufeni e ascoltare in terapia del suono.",
  "HighFreq": "6 loop WAV con notch a 11,5 e 12,0 kHz, in rumore bianco, verde e blu, per acufeni di tono acuto.",
  "Clinical": "19 loop WAV continui da 60 secondi con filtro notch tra 4 e 11 kHz per mascheramento e terapia del suono.",
  "Long": "5 tracce WAV lunghe (1 e 3 ore) di ambient, pioggia e rumori colorati per dormire, studiare e ascoltare in sottofondo.",
  "ExtAmbient": "9 loop WAV continui da 3,5 minuti di ambient, ventilatore, pioggia e rumori colorati per dormire, concentrarsi, video e podcast.",
  "Ultimate": "12 loop WAV continui da 60 secondi di rumori colorati e atmosfere quotidiane per concentrarsi, rilassarsi e dormire.",
 },
 "pt": {
  "Free": 'Pack inicial gratuito com 3 faixas WAV estendidas de notch acústico e ruído colorido para testar o som antes de escolher um pack.',
  "NotchExt": "17 faixas WAV de 3:30 com filtro notch entre 4,0 e 12,0 kHz para mascarar o zumbido e ouvir em terapia sonora.",
  "HighFreq": "6 loops WAV com notch em 11,5 e 12,0 kHz, em ruído branco, verde e azul, para zumbido de tom agudo.",
  "Clinical": "19 loops WAV contínuos de 60 segundos com filtro notch entre 4 e 11 kHz para mascaramento e terapia sonora.",
  "Long": "5 faixas WAV longas (1 e 3 horas) de ambiente, chuva e ruídos coloridos para dormir, estudar e ouvir ao fundo.",
  "ExtAmbient": "9 loops WAV contínuos de 3,5 minutos de ambiente, ventilador, chuva e ruídos coloridos para dormir, focar, vídeo e podcasts.",
  "Ultimate": "12 loops WAV contínuos de 60 segundos de ruídos coloridos e ambientes do dia a dia para focar, relaxar e dormir.",
 },
 "ja": {
  "Free": 'アコースティックノッチとカラーノイズの延長WAV 3トラックを収録した無料スターターパック。パックを選ぶ前にお試しいただけます。',
  "NotchExt": "4.0〜12.0kHzをカバーするノッチ加工の3分30秒WAV 17トラック。耳鳴りのマスキングや音響療法向けのリスニングに。",
  "HighFreq": "11.5kHzと12.0kHzにノッチを設けたWAVループ6本（ホワイト・グリーン・ブルーノイズ）。高音の耳鳴り向け。",
  "Clinical": "4〜11kHzをカバーする、継ぎ目のない60秒のノッチ加工WAVループ19本。マスキングや音響療法のリスニングに。",
  "Long": "アンビエント、雨音、カラーノイズの1時間・3時間の長尺WAV 5トラック。睡眠、勉強、BGMに。",
  "ExtAmbient": "アンビエント、ファン、雨音、カラーノイズの3.5分シームレスWAVループ9本。睡眠、集中、動画やポッドキャストに。",
  "Ultimate": "カラーノイズと日常のアンビエンスの60秒シームレスWAVループ12本。集中、リラックス、睡眠に。",
 },
 "ko": {
  "Free": '어쿠스틱 노치와 컬러 노이즈의 확장 WAV 트랙 3개가 담긴 무료 스타터 팩. 팩을 고르기 전에 소리를 먼저 들어보세요.',
  "NotchExt": "4.0~12.0kHz를 아우르는 노치 필터 3분 30초 WAV 트랙 17개. 이명 마스킹과 사운드 테라피 청취용.",
  "HighFreq": "11.5kHz와 12.0kHz에 노치를 적용한 WAV 루프 6개(화이트·그린·블루 노이즈). 높은 음의 이명용.",
  "Clinical": "4~11kHz를 아우르는 끊김 없는 60초 노치 필터 WAV 루프 19개. 마스킹과 사운드 테라피 청취용.",
  "Long": "앰비언트, 빗소리, 컬러 노이즈의 1시간·3시간 장편 WAV 트랙 5개. 수면, 공부, 배경 청취용.",
  "ExtAmbient": "앰비언트, 선풍기, 빗소리, 컬러 노이즈의 3.5분 끊김 없는 WAV 루프 9개. 수면, 집중, 영상, 팟캐스트용.",
  "Ultimate": "컬러 노이즈와 일상 앰비언스의 끊김 없는 60초 WAV 루프 12개. 집중, 휴식, 수면용.",
 },
 "ar": {
  "Free": 'حزمة تمهيدية مجانية تضم 3 مقاطع WAV ممتدة من النوتش الصوتي والضوضاء الملونة لتجربة الصوت قبل اختيار حزمة.',
  "NotchExt": "17 مقطع WAV بمرشح نوتش مدة كل منها 3:30 بين 4.0 و12.0 كيلوهرتز لإخفاء طنين الأذن والاستماع ضمن العلاج بالصوت.",
  "HighFreq": "6 حلقات WAV بفجوات عند 11.5 و12.0 كيلوهرتز بالضوضاء البيضاء والخضراء والزرقاء لطنين الأذن عالي النغمة.",
  "Clinical": "19 حلقة WAV متصلة مدة كل منها 60 ثانية بمرشح نوتش بين 4 و11 كيلوهرتز للإخفاء والعلاج بالصوت.",
  "Long": "5 مقاطع WAV طويلة (ساعة وثلاث ساعات) من الأجواء والمطر والضوضاء الملونة للنوم والدراسة والاستماع في الخلفية.",
  "ExtAmbient": "9 حلقات WAV متصلة مدة كل منها 3.5 دقائق من الأجواء والمروحة والمطر والضوضاء الملونة للنوم والتركيز والفيديو والبودكاست.",
  "Ultimate": "12 حلقة WAV متصلة مدة كل منها 60 ثانية من الضوضاء الملونة وأجواء الحياة اليومية للتركيز والاسترخاء والنوم.",
 },
 "tr": {
  "Free": 'Bir paket seçmeden önce sesi denemek için akustik notch ve renkli gürültüden 3 uzun WAV parça içeren ücretsiz başlangıç paketi.',
  "NotchExt": "4,0–12,0 kHz aralığında notch filtreli 3:30'luk 17 WAV parça; kulak çınlaması maskeleme ve ses terapisi dinlemesi için.",
  "HighFreq": "11,5 ve 12,0 kHz'de çentikli, beyaz, yeşil ve mavi gürültülü 6 WAV döngü; tiz kulak çınlaması için.",
  "Clinical": "4–11 kHz aralığında notch filtreli, kesintisiz 60 saniyelik 19 WAV döngü; maskeleme ve ses terapisi için.",
  "Long": "Uyku, ders çalışma ve arka plan dinlemesi için ambiyans, yağmur ve renkli gürültüden 1 ve 3 saatlik 5 uzun WAV parça.",
  "ExtAmbient": "Uyku, odaklanma, video ve podcast için ambiyans, vantilatör, yağmur ve renkli gürültüden 3,5 dakikalık 9 kesintisiz WAV döngü.",
  "Ultimate": "Odaklanma, rahatlama ve uyku için renkli gürültü ve gündelik ambiyanstan 60 saniyelik 12 kesintisiz WAV döngü.",
 },
 "ru": {
  "Free": 'Бесплатный стартовый пакет из 3 расширенных WAV-треков с акустическим notch и цветными шумами, чтобы попробовать звук перед выбором пакета.',
  "NotchExt": "17 WAV-треков по 3:30 с режекторным фильтром в диапазоне 4,0–12,0 кГц для маскировки тиннитуса и звуковой терапии.",
  "HighFreq": "6 WAV-лупов с режекцией на 11,5 и 12,0 кГц в белом, зелёном и синем шуме для высокого тиннитуса.",
  "Clinical": "19 бесшовных 60-секундных WAV-лупов с режекторным фильтром 4–11 кГц для маскировки и звуковой терапии.",
  "Long": "5 длинных WAV-треков (1 и 3 часа) с эмбиентом, дождём и цветными шумами для сна, учёбы и фонового прослушивания.",
  "ExtAmbient": "9 бесшовных 3,5-минутных WAV-лупов с эмбиентом, вентилятором, дождём и цветными шумами для сна, концентрации, видео и подкастов.",
  "Ultimate": "12 бесшовных 60-секундных WAV-лупов с цветными шумами и повседневным эмбиентом для концентрации, расслабления и сна.",
 },
 "nl": {
  "Free": 'Gratis startpakket met 3 uitgebreide WAV-tracks met akoestische notch en gekleurde ruis om het geluid te proberen voordat je een pakket kiest.',
  "NotchExt": "17 notch-gefilterde WAV-tracks van 3:30 tussen 4,0 en 12,0 kHz voor tinnitusmaskering en geluidstherapie.",
  "HighFreq": "6 WAV-loops met inkepingen bij 11,5 en 12,0 kHz in witte, groene en blauwe ruis voor hoge tinnitus.",
  "Clinical": "19 naadloze WAV-loops van 60 seconden met notchfilter van 4 tot 11 kHz voor maskering en geluidstherapie.",
  "Long": "5 lange WAV-tracks (1 en 3 uur) met ambient, regen en gekleurde ruis om te slapen, studeren en op de achtergrond te luisteren.",
  "ExtAmbient": "9 naadloze WAV-loops van 3,5 minuut met ambient, ventilator, regen en gekleurde ruis voor slaap, focus, video en podcasts.",
  "Ultimate": "12 naadloze WAV-loops van 60 seconden met gekleurde ruis en alledaagse ambient voor focus, ontspanning en slaap.",
 },
 "el": {
  "Free": 'Δωρεάν πακέτο εκκίνησης με 3 εκτεταμένα κομμάτια WAV ακουστικού notch και έγχρωμου θορύβου για να δοκιμάσετε τον ήχο πριν επιλέξετε πακέτο.',
  "NotchExt": "17 κομμάτια WAV διάρκειας 3:30 με φίλτρο notch από 4,0 έως 12,0 kHz για κάλυψη του εμβοού και ακρόαση ηχοθεραπείας.",
  "HighFreq": "6 WAV loops με εγκοπές στα 11,5 και 12,0 kHz σε λευκό, πράσινο και μπλε θόρυβο για εμβοές υψηλής συχνότητας.",
  "Clinical": "19 αδιάκοπα WAV loops των 60 δευτερολέπτων με φίλτρο notch από 4 έως 11 kHz για κάλυψη και ηχοθεραπεία.",
  "Long": "5 μεγάλης διάρκειας κομμάτια WAV (1 και 3 ώρες) με ambient, βροχή και έγχρωμους θορύβους για ύπνο, μελέτη και ακρόαση στο παρασκήνιο.",
  "ExtAmbient": "9 αδιάκοπα WAV loops των 3,5 λεπτών με ambient, ανεμιστήρα, βροχή και έγχρωμους θορύβους για ύπνο, συγκέντρωση, βίντεο και podcast.",
  "Ultimate": "12 αδιάκοπα WAV loops των 60 δευτερολέπτων με έγχρωμους θορύβους και καθημερινό ambient για συγκέντρωση, χαλάρωση και ύπνο.",
 },
 "hi": {
  "Free": 'एकॉस्टिक नॉच और कलर नॉइज़ के 3 विस्तारित WAV ट्रैक वाला मुफ़्त स्टार्टर पैक, पैक चुनने से पहले आवाज़ आज़माने के लिए।',
  "NotchExt": "4.0–12.0 kHz में नॉच फ़िल्टर वाले 3:30 के 17 WAV ट्रैक, टिनिटस मास्किंग और साउंड थेरेपी सुनने के लिए।",
  "HighFreq": "11.5 और 12.0 kHz पर नॉच वाले 6 WAV लूप (व्हाइट, ग्रीन और ब्लू नॉइज़), ऊँची पिच वाली टिनिटस के लिए।",
  "Clinical": "4–11 kHz में नॉच फ़िल्टर वाले बिना जोड़ के 60 सेकंड के 19 WAV लूप, मास्किंग और साउंड थेरेपी के लिए।",
  "Long": "नींद, पढ़ाई और बैकग्राउंड सुनने के लिए एम्बिएंट, बारिश और कलर नॉइज़ के 1 और 3 घंटे के 5 लंबे WAV ट्रैक।",
  "ExtAmbient": "नींद, फ़ोकस, वीडियो और पॉडकास्ट के लिए एम्बिएंट, पंखा, बारिश और कलर नॉइज़ के 3.5 मिनट के 9 सहज WAV लूप।",
  "Ultimate": "फ़ोकस, आराम और नींद के लिए कलर नॉइज़ और रोज़मर्रा के माहौल के 60 सेकंड के 12 सहज WAV लूप।",
 },
 "zh": {
  "Free": '免费入门包，含 3 条声学陷波与彩色噪音的加长 WAV 音轨，可在选购音频包之前先试听。',
  "NotchExt": "17 条覆盖 4.0–12.0 kHz、每条 3 分 30 秒的陷波滤波 WAV 音轨，适用于耳鸣掩蔽和声音疗法聆听。",
  "HighFreq": "6 个在 11.5 和 12.0 kHz 设有陷波的 WAV 循环（白噪音、绿噪音、蓝噪音），适合高音调耳鸣。",
  "Clinical": "19 个覆盖 4–11 kHz 的无缝 60 秒陷波滤波 WAV 循环，用于掩蔽和声音疗法聆听。",
  "Long": "5 条 1 小时和 3 小时的长篇 WAV 音轨，包含环境音、雨声和彩色噪音，适合睡眠、学习和背景聆听。",
  "ExtAmbient": "9 个 3.5 分钟的无缝 WAV 循环，包含环境音、风扇声、雨声和彩色噪音，适合睡眠、专注、视频和播客。",
  "Ultimate": "12 个 60 秒的无缝 WAV 循环，包含彩色噪音和日常环境音，适合专注、放松和睡眠。",
 },
 "sv": {
  "Free": 'Gratis startpaket med 3 utökade WAV-spår med akustisk notch och färgat brus, så att du kan prova ljudet innan du väljer ett paket.',
  "NotchExt": "17 notch-filtrerade WAV-spår på 3:30 mellan 4,0 och 12,0 kHz för tinnitusmaskering och ljudterapi.",
  "HighFreq": "6 WAV-loopar med notch vid 11,5 och 12,0 kHz i vitt, grönt och blått brus för ljus tinnitus.",
  "Clinical": "19 sömlösa WAV-loopar på 60 sekunder med notch-filter mellan 4 och 11 kHz för maskering och ljudterapi.",
  "Long": "5 långa WAV-spår (1 och 3 timmar) med ambient, regn och färgat brus för sömn, studier och bakgrundslyssning.",
  "ExtAmbient": "9 sömlösa WAV-loopar på 3,5 minuter med ambient, fläkt, regn och färgat brus för sömn, fokus, video och podcasts.",
  "Ultimate": "12 sömlösa WAV-loopar på 60 sekunder med färgat brus och vardagsambient för fokus, avslappning och sömn.",
 },
}


# --- Ecosistema: descripciones del bundle y lenguaje no médico (EN/ES) ---
ALL_ACCESS_DESC = {'ar': 'جميع الحزم الست في باقة واحدة: 68 مقطع WAV من النوتش الصوتي والأجواء والمطر والضوضاء الملونة بسعر الباقة.',
 'de': 'Alle 6 Pakete in einem Bundle: 68 WAV-Tracks mit akustischem Notch, Ambient, Regen und Farbrauschen zum Bundle-Preis.',
 'el': 'Και τα 6 πακέτα σε ένα bundle: 68 κομμάτια WAV με ακουστικό notch, ambient, βροχή και έγχρωμους θορύβους σε τιμή bundle.',
 'en': 'All 6 packs in one bundle: 68 WAV tracks of acoustic notch, ambient, rain and color noise at a bundle price.',
 'es': 'Los 6 packs en un solo paquete: 68 pistas WAV de notch acústico, ambiente, lluvia y ruidos de color a precio de bundle.',
 'fr': "Les 6 packs en un seul bundle : 68 pistes WAV de notch acoustique, d'ambiance, de pluie et de bruits colorés à prix réduit.",
 'hi': 'सभी 6 पैक एक बंडल में: एकॉस्टिक नॉच, एम्बिएंट, बारिश और कलर नॉइज़ के 68 WAV ट्रैक बंडल कीमत पर।',
 'it': 'Tutti i 6 pack in un unico bundle: 68 tracce WAV di notch acustico, ambient, pioggia e rumori colorati a prezzo scontato.',
 'ja': '6パックすべてをまとめたバンドル。アコースティック・ノッチ、アンビエント、雨、カラーノイズの68本のWAVトラックをお得な価格で。',
 'ko': '6개 팩을 하나로 묶은 번들: 어쿠스틱 노치, 앰비언트, 빗소리, 컬러 노이즈 WAV 트랙 68개를 번들 가격으로.',
 'nl': 'Alle 6 packs in één bundel: 68 WAV-tracks met akoestische notch, ambient, regen en gekleurde ruis tegen bundelprijs.',
 'pt': 'Os 6 packs em um único bundle: 68 faixas WAV de notch acústico, ambiente, chuva e ruídos coloridos com preço de pacote.',
 'ru': 'Все 6 паков в одном наборе: 68 WAV-треков с акустическим нотч-фильтром, эмбиентом, дождём и цветными шумами по цене набора.',
 'sv': 'Alla 6 paket i en bundle: 68 WAV-spår med akustisk notch, ambient, regn och färgat brus till bundlepris.',
 'tr': '6 paketin tamamı tek bir pakette: akustik notch, ambient, yağmur ve renkli gürültüden oluşan 68 WAV parçası, paket fiyatıyla.',
 'zh': '6个音频包合为一套：68条WAV音轨，涵盖声学陷波、氛围、雨声和彩色噪音，享套装价。'}
for _lang, _txt in ALL_ACCESS_DESC.items():
    DESC.setdefault(_lang, {})["AllAccess"] = _txt

DESC["en"].update({
    "NotchExt": "17 notch-filtered WAV tracks of 3:30 across 4.0–12.0 kHz for sound masking and focused listening.",
    "HighFreq": "6 WAV loops with notches at 11.5 and 12.0 kHz, in white, green and blue noise, for high-frequency sound masking.",
    "Clinical": "19 seamless 60-second notch-filtered WAV loops covering 4–11 kHz for sound masking and focused listening.",
})
DESC["es"].update({
    "NotchExt": "17 pistas WAV de 3:30 con filtro notch entre 4.0 y 12.0 kHz para enmascaramiento sonoro y escucha enfocada.",
    "HighFreq": "6 bucles WAV con muesca en 11.5 y 12.0 kHz, en ruido blanco, verde y azul, para enmascaramiento sonoro de frecuencias agudas.",
    "Clinical": "19 bucles WAV sin cortes de 60 segundos con filtro notch entre 4 y 11 kHz para enmascaramiento sonoro y escucha enfocada.",
})


FREE_TAG = {'en': 'Free', 'es': 'Gratis', 'de': 'Gratis', 'fr': 'Gratuit', 'it': 'Gratis', 'pt': 'Grátis', 'ja': '無料', 'ko': '무료', 'ar': 'مجاني', 'tr': 'Ücretsiz', 'ru': 'Бесплатно', 'nl': 'Gratis', 'el': 'Δωρεάν', 'hi': 'मुफ़्त', 'zh': '免费', 'sv': 'Gratis'}


def apply_products(T, URLS):
    """Sobrescribe nombre/precio/descripción/URL de los productos en T y URLS (16 idiomas)."""
    for key, (url, title, tag, _icon) in PRODUCTS.items():
        URLS["g" + key] = url
    for lang, tdict in T.items():
        d = DESC.get(lang, DESC["en"])
        for key, (_url, title, tag, _icon) in PRODUCTS.items():
            tdict["p" + key] = title
            tdict["t" + key] = tag if tag else FREE_TAG.get(lang, FREE_TAG["en"])
            if key in d:
                tdict["d" + key] = d[key]
            elif ("d" + key) not in tdict:
                tdict["d" + key] = DESC["en"][key]
