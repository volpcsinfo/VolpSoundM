// ===== Datos compartidos (URLs y jerarquía de monetización) =====
const URLS = {
    youtubeSub: "https://youtube.com/@volpsound?sub_confirmation=1",
    app: "https://play.google.com/store/apps/details?id=com.volpcs.volptasksapp",
    gumroadStore: "https://volpsound.gumroad.com",
    spotify: "https://open.spotify.com/intl-es/artist/13FTmj2I6k1Cp0mE8f2nvO?si=wnLcuiNARVCcVZN-f3CS2A",
    apple: "https://music.apple.com/es/artist/volpsound/1885946987",
    gNotchExt: "https://volpsound.gumroad.com/l/oxpgry",
    gHighFreq: "https://volpsound.gumroad.com/l/flkeeh",
    gBabySleep: "https://volpsound.gumroad.com/l/qvncnp",
    gExtAmbient: "https://volpsound.gumroad.com/l/mlkgtv",
    gClinical: "https://volpsound.gumroad.com/l/bdhtq",
    gUltimate: "https://volpsound.gumroad.com/l/wnuwyt"
};

const SOCIALS = [
    { nombre: "YouTube", url: URLS.youtubeSub },
    { nombre: "Gumroad", url: URLS.gumroadStore },
    { nombre: "App Android", url: URLS.app },
    { nombre: "Apple Music", url: URLS.apple },
    { nombre: "Spotify", url: URLS.spotify }
];

// ===== Textos por idioma =====
const T = {
    en: {
        tagline: "Clinical Sound Therapy, Soundscapes & Uncompressed WAV Audio",
        bio: "Precision frequencies and seamless uncompressed loops engineered for tinnitus relief, deep sleep, focus, and media production.",
        badges: ["🎧 Uncompressed WAV Audio", "🛡️ Secure Checkout (Gumroad / Google)", "📜 Royalty-Free License"],
        social: "Direct access & official channels",
        copy: "© 2026 VolpSound Audio. All rights reserved.",
        sec: [
            "🚀 Subscribe & Daily Audio Tool",
            "🛒 Official Gumroad Store & WAV Bundles (Direct Download)",
            "🎵 Music Streaming Platforms"
        ],
        ytMainTitle: "Subscribe to VolpSound on YouTube",
        ytMainDesc: "Join 11-hour sound therapy sessions, black-screen sleep loops, tinnitus masking, and deep focus frequencies.",
        appTitle: "VolpSound Audio Generator (Android App)",
        appDesc: "Generate custom therapeutic frequencies, color noises, and ambient soundscapes on your phone via Google Play.",
        storeTitle: "Explore Full WAV Store on Gumroad",
        storeDesc: "Browse all 6 uncompressed WAV packs and licensing options in our official Gumroad storefront.",
        spDesc: "Stream our soundscapes and relaxation tracks continuously on Spotify.",
        amDesc: "Enjoy high-quality VolpSound audio directly on Apple Music.",
        ytmDesc: "Listen to official tracks and extended loops on YouTube / YouTube Music.",
        storeTag: "All 6 Packs",
        listen: "Listen",
        subscribe: "Subscribe",
        pNotchExt: "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        dNotchExt: "Extended 3:30 notch-filtered tracks across 4.0 kHz – 12.0 kHz for targeted tinnitus masking and relief.",
        tNotchExt: "$16 USD",
        pHighFreq: "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        dHighFreq: "Focused high-frequency notch audio targeting 11.5 kHz and 12.0 kHz tonal ringing.",
        tHighFreq: "$12 USD",
        pBabySleep: "VolpSound: Baby Sleep & Soothing Ambience Pack (WAV)",
        dBabySleep: "Gentle, soothing WAV soundscapes and calming ambience crafted for restful sleep.",
        tBabySleep: "$12 USD",
        pExtAmbient: "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        dExtAmbient: "Extended 3.5-minute seamless ambient and sleep tracks, ideal for video editing, podcasts, and relaxation.",
        tExtAmbient: "$16 USD",
        pClinical: "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        dClinical: "Comprehensive clinical notched noise bundle engineered for structured tinnitus sound therapy.",
        tClinical: "$19 USD",
        pUltimate: "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        dUltimate: "Complete collection of ambient soundscapes, sleep audio, and color noise loops in uncompressed WAV.",
        tUltimate: "$12 USD"
    },
    es: {
        tagline: "Terapia de Sonido Clínica, Paisajes Sonoros & Audio WAV",
        bio: "Frecuencias de precisión y bucles limpios sin compresión diseñados para el alivio del tinnitus, descanso profundo, enfoque y producción multimedia.",
        badges: ["🎧 Audio WAV Sin Compresión", "🛡️ Pago Seguro (Gumroad / Google)", "📜 Licencia Royalty-Free"],
        social: "Acceso directo y canales oficiales",
        copy: "© 2026 VolpSound Audio. Todos los derechos reservados.",
        sec: [
            "🚀 Suscríbete y Herramienta Diaria",
            "🛒 Tienda Oficial en Gumroad y Paquetes WAV (Descarga Directa)",
            "🎵 Plataformas de Streaming Musical"
        ],
        ytMainTitle: "Suscríbete a VolpSound en YouTube",
        ytMainDesc: "Accede a sesiones de terapia sonora de 11 horas, pantalla negra para dormir, enmascaramiento de tinnitus y enfoque profundo.",
        appTitle: "Generador de Audio VolpSound (App Android)",
        appDesc: "Crea frecuencias terapéuticas, ruidos de color y ambientes personalizados desde tu móvil en Google Play.",
        storeTitle: "Ver Toda la Tienda WAV en Gumroad",
        storeDesc: "Explora los 6 paquetes de audio WAV sin compresión y licencias en nuestra tienda oficial de Gumroad.",
        spDesc: "Escucha nuestros paisajes sonoros y pistas de relajación en streaming continuo en Spotify.",
        amDesc: "Disfruta de la mejor calidad de audio de VolpSound directamente en Apple Music.",
        ytmDesc: "Escucha pistas oficiales y bucles extendidos en YouTube / YouTube Music.",
        storeTag: "6 Paquetes",
        listen: "Escuchar",
        subscribe: "Suscribirse",
        pNotchExt: "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        dNotchExt: "Pistas extendidas de 3:30 con filtro de muesca entre 4.0 kHz y 12.0 kHz para enmascaramiento y alivio del tinnitus.",
        tNotchExt: "$16 USD",
        pHighFreq: "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        dHighFreq: "Paquete de muesca de alta frecuencia enfocado en pitidos agudos de 11.5 kHz y 12.0 kHz.",
        tHighFreq: "$12 USD",
        pBabySleep: "VolpSound: Baby Sleep & Soothing Ambience Pack (WAV)",
        dBabySleep: "Ambientes suaves y relajantes en WAV pensados para acompañar el descanso y el sueño.",
        tBabySleep: "$12 USD",
        pExtAmbient: "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        dExtAmbient: "Pistas extendidas de 3.5 minutos sin cortes abruptos, ideales para edición de video, podcasts y relajación.",
        tExtAmbient: "$16 USD",
        pClinical: "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        dClinical: "Bundle clínico de terapia sonora con ruido con muesca para alivio dirigido del tinnitus.",
        tClinical: "$19 USD",
        pUltimate: "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        dUltimate: "Colección completa de paisajes ambientales, sueño y ruidos de color en calidad WAV sin compresión.",
        tUltimate: "$12 USD"
    },
    de: {
        tagline: "Klinische Klangtherapie, Klanglandschaften & Unkomprimiertes WAV-Audio",
        bio: "Präzisionsfrequenzen und nahtlose unkomprimierte Loops zur Tinnitus-Linderung, für tiefen Schlaf, Fokus und Medienproduktion.",
        badges: ["🎧 Unkomprimiertes WAV-Audio", "🛡️ Sicherer Kauf (Gumroad / Google)", "📜 Lizenzfrei (Royalty-Free)"],
        social: "Direktzugriff & offizielle Kanäle",
        copy: "© 2026 VolpSound Audio. Alle Rechte vorbehalten.",
        sec: [
            "🚀 Kanal abonnieren & tägliches Audio-Tool",
            "🛒 Offizieller Gumroad-Shop & WAV-Pakete (Direktdownload)",
            "🎵 Musik-Streaming-Plattformen"
        ],
        ytMainTitle: "VolpSound auf YouTube abonnieren",
        ytMainDesc: "11-Stunden-Klangtherapien, Black-Screen-Schlafloops, Tinnitus-Maskierung und Fokus-Frequenzen.",
        appTitle: "VolpSound Audio-Generator (Android-App)",
        appDesc: "Erstellen Sie therapeutische Frequenzen, Farbrauschen und Klangwelten direkt auf Ihrem Smartphone über Google Play.",
        storeTitle: "Gesamten WAV-Shop auf Gumroad ansehen",
        storeDesc: "Entdecken Sie alle 6 unkomprimierten WAV-Pakete und Lizenzen in unserem offiziellen Gumroad-Shop.",
        spDesc: "Hören Sie unsere Klanglandschaften und Entspannungstracks im Stream auf Spotify.",
        amDesc: "Genießen Sie VolpSound in hoher Audioqualität direkt auf Apple Music.",
        ytmDesc: "Entdecken Sie offizielle Tracks und erweiterte Loops auf YouTube / YouTube Music.",
        storeTag: "Alle 6 Pakete",
        listen: "Anhören",
        subscribe: "Abonnieren",
        pNotchExt: "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        dNotchExt: "Erweiterte 3:30-Notch-Tracks von 4,0 kHz bis 12,0 kHz zur gezielten Tinnitus-Maskierung.",
        tNotchExt: "$16 USD",
        pHighFreq: "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        dHighFreq: "Hochfrequenz-Notch-Paket speziell für 11,5 kHz und 12,0 kHz.",
        tHighFreq: "$12 USD",
        pBabySleep: "VolpSound: Baby Sleep & Soothing Ambience Pack (WAV)",
        dBabySleep: "Sanfte WAV-Klangwelten und beruhigende Umgebungen für erholsamen Schlaf.",
        tBabySleep: "$12 USD",
        pExtAmbient: "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        dExtAmbient: "Erweiterte 3,5-Minuten-Tracks ohne harte Schnitte, ideal für Videos, Podcasts und Entspannung.",
        tExtAmbient: "$16 USD",
        pClinical: "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        dClinical: "Umfassendes Notch-Klangtherapie-Bundle für gezielte Tinnitus-Unterstützung.",
        tClinical: "$19 USD",
        pUltimate: "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        dUltimate: "Komplettpaket mit Ambient-, Schlaf- und Farbrausch-Loops in unkomprimierter WAV-Qualität.",
        tUltimate: "$12 USD"
    },
    fr: {
        tagline: "Thérapie Sonore Clinique, Paysages Sonores & Audio WAV Non Compressé",
        bio: "Fréquences de précision et boucles sans compression conçues pour le soulagement des acouphènes, le sommeil profond et la concentration.",
        badges: ["🎧 Audio WAV Non Compressé", "🛡️ Paiement Sécurisé (Gumroad / Google)", "📜 Licence Libre de Droits"],
        social: "Accès direct et chaînes officielles",
        copy: "© 2026 VolpSound Audio. Tous droits réservés.",
        sec: [
            "🚀 S'abonner & Outil Audio Quotidien",
            "🛒 Boutique Gumroad & Packs WAV (Téléchargement Direct)",
            "🎵 Plateformes de Streaming Musical"
        ],
        ytMainTitle: "S'abonner à VolpSound sur YouTube",
        ytMainDesc: "Sessions de thérapie sonore de 11 h, boucles écran noir pour dormir, masquage des acouphènes et concentration.",
        appTitle: "Générateur Audio VolpSound (App Android)",
        appDesc: "Créez vos propres fréquences thérapeutiques et bruits colorés directement depuis votre mobile sur Google Play.",
        storeTitle: "Voir toute la boutique WAV sur Gumroad",
        storeDesc: "Parcourez nos 6 packs audio WAV non compressés et options de licence dans notre boutique officielle.",
        spDesc: "Écoutez nos paysages sonores et pistes de relaxation en continu sur Spotify.",
        amDesc: "Profitez de la qualité audio VolpSound directement sur Apple Music.",
        ytmDesc: "Découvrez les pistes officielles et boucles étendues sur YouTube / YouTube Music.",
        storeTag: "6 Packs",
        listen: "Écouter",
        subscribe: "S'abonner",
        pNotchExt: "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        dNotchExt: "Pistes étendues de 3:30 avec filtre coupe-bande de 4,0 kHz à 12,0 kHz pour le soulagement des acouphènes.",
        tNotchExt: "$16 USD",
        pHighFreq: "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        dHighFreq: "Pack haute fréquence ciblant les sifflements à 11,5 kHz et 12,0 kHz.",
        tHighFreq: "$12 USD",
        pBabySleep: "VolpSound: Baby Sleep & Soothing Ambience Pack (WAV)",
        dBabySleep: "Ambiances WAV douces et apaisantes conçues pour favoriser un sommeil paisible.",
        tBabySleep: "$12 USD",
        pExtAmbient: "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        dExtAmbient: "Pistes étendues de 3,5 minutes sans coupure, idéales pour le montage vidéo, podcasts et détente.",
        tExtAmbient: "$16 USD",
        pClinical: "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        dClinical: "Bundle clinique de thérapie sonore par bruit filtré pour le soulagement ciblé des acouphènes.",
        tClinical: "$19 USD",
        pUltimate: "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        dUltimate: "Collection complète d'ambiances, sommeil et bruits colorés en WAV non compressé.",
        tUltimate: "$12 USD"
    },
    it: {
        tagline: "Terapia del Suono Clinica, Paesaggi Sonori & Audio WAV Non Compresso",
        bio: "Frequenze di precisione e loop continui senza compressione progettati per il sollievo dall'acufene, il sonno profondo e la concentrazione.",
        badges: ["🎧 Audio WAV Non Compresso", "🛡️ Pagamento Sicuro (Gumroad / Google)", "📜 Licenza Royalty-Free"],
        social: "Accesso diretto e canali ufficiali",
        copy: "© 2026 VolpSound Audio. Tutti i diritti riservati.",
        sec: [
            "🚀 Iscriviti & Strumento Audio Quotidiano",
            "🛒 Store Gumroad e Pacchetti WAV (Download Diretto)",
            "🎵 Piattaforme di Streaming Musicale"
        ],
        ytMainTitle: "Iscriviti a VolpSound su YouTube",
        ytMainDesc: "Sessioni di terapia sonora da 11 ore, schermo nero per il sonno, mascheramento acufeni e focus profondo.",
        appTitle: "Generatore Audio VolpSound (App Android)",
        appDesc: "Crea frequenze terapeutiche personalizzate, rumori colorati e ambienti sonori dal tuo dispositivo su Google Play.",
        storeTitle: "Esplora tutto lo Store WAV su Gumroad",
        storeDesc: "Scopri tutti i 6 pacchetti audio WAV non compressi e le opzioni di licenza nel nostro store ufficiale.",
        spDesc: "Ascolta i nostri paesaggi sonori e tracce rilassanti in streaming su Spotify.",
        amDesc: "Goditi l'audio VolpSound direttamente su Apple Music.",
        ytmDesc: "Esplora tracce ufficiali e loop estesi su YouTube / YouTube Music.",
        storeTag: "6 Pacchetti",
        listen: "Ascolta",
        subscribe: "Iscriviti",
        pNotchExt: "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        dNotchExt: "Tracce estese da 3:30 con filtro notch da 4,0 kHz a 12,0 kHz per il sollievo mirato dall'acufene.",
        tNotchExt: "$16 USD",
        pHighFreq: "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        dHighFreq: "Pacchetto notch ad alta frequenza mirato a 11,5 kHz e 12,0 kHz.",
        tHighFreq: "$12 USD",
        pBabySleep: "VolpSound: Baby Sleep & Soothing Ambience Pack (WAV)",
        dBabySleep: "Ambienti sonori WAV dolci e rilassanti pensati per il riposo e il sonno.",
        tBabySleep: "$12 USD",
        pExtAmbient: "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        dExtAmbient: "Tracce estese da 3,5 minuti senza tagli bruschi, ideali per montaggio video, podcast e relax.",
        tExtAmbient: "$16 USD",
        pClinical: "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        dClinical: "Bundle clinico di terapia sonora notch per il sollievo mirato dall'acufene.",
        tClinical: "$19 USD",
        pUltimate: "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        dUltimate: "Collezione completa di ambienti, sonno e rumori colorati in qualità WAV non compressa.",
        tUltimate: "$12 USD"
    },
    pt: {
        tagline: "Terapia Sonora Clínica, Paisagens Sonoras & Áudio WAV Sem Compressão",
        bio: "Frequências de precisão e loops contínuos sem compressão, criados para o alívio do zumbido, sono profundo, foco e produção de mídia.",
        badges: ["🎧 Áudio WAV Sem Compressão", "🛡️ Pagamento Seguro (Gumroad / Google)", "📜 Licença Royalty-Free"],
        social: "Acesso direto e canais oficiais",
        copy: "© 2026 VolpSound Audio. Todos os direitos reservados.",
        sec: [
            "🚀 Inscreva-se & Ferramenta Diária",
            "🛒 Loja Oficial no Gumroad e Pacotes WAV (Download Direto)",
            "🎵 Plataformas de Streaming Musical"
        ],
        ytMainTitle: "Inscreva-se na VolpSound no YouTube",
        ytMainDesc: "Sessões de terapia sonora de 11h, tela preta para dormir, mascaramento de zumbido e foco profundo.",
        appTitle: "Gerador de Áudio VolpSound (App Android)",
        appDesc: "Crie frequências terapêuticas, ruídos coloridos e ambientes sonoros personalizados direto do seu celular no Google Play.",
        storeTitle: "Ver Toda a Loja WAV no Gumroad",
        storeDesc: "Explore todos os 6 pacotes de áudio WAV sem compressão e licenças na nossa loja oficial do Gumroad.",
        spDesc: "Ouça nossas paisagens sonoras e faixas de relaxamento no Spotify.",
        amDesc: "Aproveite o áudio da VolpSound diretamente no Apple Music.",
        ytmDesc: "Explore faixas oficiais e loops estendidos no YouTube / YouTube Music.",
        storeTag: "6 Pacotes",
        listen: "Ouvir",
        subscribe: "Inscrever-se",
        pNotchExt: "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        dNotchExt: "Faixas estendidas de 3:30 com filtro notch de 4,0 kHz a 12,0 kHz para alívio do zumbido.",
        tNotchExt: "$16 USD",
        pHighFreq: "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        dHighFreq: "Pacote notch de alta frequência focado em 11,5 kHz e 12,0 kHz.",
        tHighFreq: "$12 USD",
        pBabySleep: "VolpSound: Baby Sleep & Soothing Ambience Pack (WAV)",
        dBabySleep: "Ambientes WAV suaves e relaxantes pensados para o sono e descanso.",
        tBabySleep: "$12 USD",
        pExtAmbient: "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        dExtAmbient: "Faixas estendidas de 3,5 minutos sem cortes bruscos, ideais para edição de vídeo, podcasts e relaxamento.",
        tExtAmbient: "$16 USD",
        pClinical: "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        dClinical: "Bundle clínico de terapia sonora notch para alívio direcionado do zumbido.",
        tClinical: "$19 USD",
        pUltimate: "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        dUltimate: "Coleção completa de ambientes, sono e ruídos coloridos em WAV sem compressão.",
        tUltimate: "$12 USD"
    },
    ja: {
        tagline: "臨床サウンドセラピー、サウンドスケープ＆非圧縮WAVオーディオ",
        bio: "耳鳴りの緩和、深い睡眠、集中、メディア制作のために設計された、高精度の周波数とシームレスな非圧縮ループ。",
        badges: ["🎧 非圧縮WAVオーディオ", "🛡️ 安全な決済 (Gumroad / Google)", "📜 ロイヤリティフリーライセンス"],
        social: "ダイレクトアクセス＆公式チャンネル",
        copy: "© 2026 VolpSound Audio. All rights reserved.",
        sec: [
            "🚀 チャンネル登録＆毎日使えるアプリ",
            "🛒 Gumroad公式ストア＆WAVバンドル（直接ダウンロード）",
            "🎵 音楽ストリーミングプラットフォーム"
        ],
        ytMainTitle: "YouTubeでVolpSoundをチャンネル登録",
        ytMainDesc: "11時間のサウンドセラピー、ブラックスクリーン睡眠ループ、耳鳴りマスキング、集中用周波数を配信中。",
        appTitle: "VolpSound オーディオジェネレーター (Androidアプリ)",
        appDesc: "Google Playから、治療用周波数、カラーノイズ、アンビエントサウンドをスマートフォンで自由に作成できます。",
        storeTitle: "Gumroadの全WAVストアを見る",
        storeDesc: "公式Gumroadストアで、全6種類の非圧縮WAVパックとライセンスを確認できます。",
        spDesc: "Spotifyでサウンドスケープとリラックストラックをストリーミング再生。",
        amDesc: "Apple MusicでVolpSoundの高音質オーディオを楽しめます。",
        ytmDesc: "YouTube / YouTube Musicで公式トラックや拡張ループを聴く。",
        storeTag: "全6パック",
        listen: "聴く",
        subscribe: "登録",
        pNotchExt: "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        dNotchExt: "4.0kHz〜12.0kHzの耳鳴り緩和・マスキング向け3分30秒ノッチフィルター音源。",
        tNotchExt: "$16 USD",
        pHighFreq: "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        dHighFreq: "11.5kHzおよび12.0kHzの高音域耳鳴りに特化したノッチパック。",
        tHighFreq: "$12 USD",
        pBabySleep: "VolpSound: Baby Sleep & Soothing Ambience Pack (WAV)",
        dBabySleep: "穏やかな眠りとリラックスのためのやさしいWAV環境音パック。",
        tBabySleep: "$12 USD",
        pExtAmbient: "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        dExtAmbient: "動画編集やポッドキャスト、リラックスに最適な3.5分拡張トラック。",
        tExtAmbient: "$16 USD",
        pClinical: "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        dClinical: "耳鳴りサウンドセラピー向けに設計されたノッチノイズバンドル。",
        tClinical: "$19 USD",
        pUltimate: "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        dUltimate: "アンビエント、睡眠、カラーノイズのループを収録した非圧縮WAVパック。",
        tUltimate: "$12 USD"
    },
    ko: {
        tagline: "임상 사운드 테라피, 사운드스케이프 & 무손실 WAV 오디오",
        bio: "이명 완화, 깊은 수면, 집중, 미디어 제작을 위해 설계된 정밀 주파수와 끊김 없는 무압축 루프.",
        badges: ["🎧 무압축 WAV 오디오", "🛡️ 안전 결제 (Gumroad / Google)", "📜 로열티 프리 라이선스"],
        social: "바로가기 및 공식 채널",
        copy: "© 2026 VolpSound Audio. All rights reserved.",
        sec: [
            "🚀 구독하기 및 매일 쓰는 오디오 앱",
            "🛒 Gumroad 공식 스토어 및 WAV 번들 (직접 다운로드)",
            "🎵 음악 스트리밍 플랫폼"
        ],
        ytMainTitle: "YouTube에서 VolpSound 구독하기",
        ytMainDesc: "11시간 사운드 테라피, 블랙스크린 수면 루프, 이명 마스킹 및 집중 주파수를 만나보세요.",
        appTitle: "VolpSound 오디오 제너레이터 (Android 앱)",
        appDesc: "Google Play에서 치료용 주파수, 컬러 노이즈, 앰비언트 사운드를 스마트폰으로 직접 만들어 보세요.",
        storeTitle: "Gumroad 전체 WAV 스토어 보기",
        storeDesc: "공식 Gumroad 스토어에서 6개의 무압축 WAV 팩과 라이선스 옵션을 확인하세요.",
        spDesc: "Spotify에서 사운드스케이프와 휴식 트랙을 스트리밍으로 들어보세요.",
        amDesc: "Apple Music에서 VolpSound의 고음질 오디오를 즐기세요.",
        ytmDesc: "YouTube / YouTube Music에서 공식 트랙과 확장 루프를 감상하세요.",
        storeTag: "6개 팩",
        listen: "듣기",
        subscribe: "구독",
        pNotchExt: "Extended 3.30-Min Tinnitus Notch Collection (4.0 kHz – 12.0 kHz)",
        dNotchExt: "이명 완화 및 마스킹을 위한 4.0kHz~12.0kHz 확장 3:30 노치 필터 트랙.",
        tNotchExt: "$16 USD",
        pHighFreq: "High-Frequency Tinnitus Notch Pack (11.5 kHz & 12.0 kHz)",
        dHighFreq: "11.5kHz 및 12.0kHz 고주파 이명을 겨냥한 노치 팩.",
        tHighFreq: "$12 USD",
        pBabySleep: "VolpSound: Baby Sleep & Soothing Ambience Pack (WAV)",
        dBabySleep: "편안한 수면과 휴식을 위한 부드러운 WAV 앰비언스 팩.",
        tBabySleep: "$12 USD",
        pExtAmbient: "VolpSound: Extended Ambient & Sleep Soundscapes (3.5 Min Loops)",
        dExtAmbient: "영상 편집, 팟캐스트 및 휴식에 이상적인 3.5분 확장 트랙.",
        tExtAmbient: "$16 USD",
        pClinical: "Clinical Notched Sound Therapy Bundle for Tinnitus Relief",
        dClinical: "이명 사운드 테라피를 위해 설계된 노치 노이즈 번들.",
        tClinical: "$19 USD",
        pUltimate: "VolpSound: Ultimate Ambient, Sleep & Color Noise Pack",
        dUltimate: "앰비언트, 수면 및 컬러 노이즈 루프를 담은 무압축 WAV 패키지.",
        tUltimate: "$12 USD"
    }
};

// ===== Construcción de las secciones por prioridad de CEO (Crecimiento + App -> Venta Directa -> Streaming) =====
function buildCategorias(t) {
    return [
        {
            titulo: t.sec[0],
            items: [
                {
                    titulo: t.ytMainTitle,
                    desc: t.ytMainDesc,
                    url: URLS.youtubeSub,
                    tag: t.subscribe,
                    icon: "📺",
                    featured: true
                },
                {
                    titulo: t.appTitle,
                    desc: t.appDesc,
                    url: URLS.app,
                    tag: "Google Play",
                    icon: "🎛️",
                    featured: true
                }
            ]
        },
        {
            titulo: t.sec[1],
            items: [
                {
                    titulo: t.storeTitle,
                    desc: t.storeDesc,
                    url: URLS.gumroadStore,
                    tag: t.storeTag,
                    icon: "🛍️",
                    featured: true
                },
                {
                    titulo: t.pNotchExt,
                    desc: t.dNotchExt,
                    url: URLS.gNotchExt,
                    tag: t.tNotchExt,
                    icon: "🎚️"
                },
                {
                    titulo: t.pHighFreq,
                    desc: t.dHighFreq,
                    url: URLS.gHighFreq,
                    tag: t.tHighFreq,
                    icon: "🔔"
                },
                {
                    titulo: t.pBabySleep,
                    desc: t.dBabySleep,
                    url: URLS.gBabySleep,
                    tag: t.tBabySleep,
                    icon: "🧸"
                },
                {
                    titulo: t.pExtAmbient,
                    desc: t.dExtAmbient,
                    url: URLS.gExtAmbient,
                    tag: t.tExtAmbient,
                    icon: "🎬"
                },
                {
                    titulo: t.pClinical,
                    desc: t.dClinical,
                    url: URLS.gClinical,
                    tag: t.tClinical,
                    icon: "🩺"
                },
                {
                    titulo: t.pUltimate,
                    desc: t.dUltimate,
                    url: URLS.gUltimate,
                    tag: t.tUltimate,
                    icon: "🌙"
                }
            ]
        },
        {
            titulo: t.sec[2],
            items: [
                { titulo: "Apple Music", desc: t.amDesc, url: URLS.apple, tag: t.listen, icon: "🍎" },
                { titulo: "Spotify", desc: t.spDesc, url: URLS.spotify, tag: t.listen, icon: "🟢" },
                { titulo: "YouTube / YouTube Music", desc: t.ytmDesc, url: URLS.youtubeSub, tag: t.subscribe, icon: "🎶" }
            ]
        }
    ];
}

// ===== Render =====
function el(tag, className, text) {
    const e = document.createElement(tag);
    if (className) e.className = className;
    if (text !== undefined) e.textContent = text;
    return e;
}

function render(lang) {
    const t = T[lang] || T.en;
    document.documentElement.lang = lang;

    document.getElementById("ui-tagline").textContent = t.tagline;
    document.getElementById("ui-bio").textContent = t.bio;
    document.getElementById("ui-social-title").textContent = t.social;
    document.getElementById("ui-copyright").textContent = t.copy;

    const badges = document.getElementById("trust-badges-container");
    badges.innerHTML = "";
    t.badges.forEach(b => badges.appendChild(el("span", "badge", b)));

    const cont = document.getElementById("links-container");
    cont.innerHTML = "";
    buildCategorias(t).forEach(cat => {
        const section = el("section", "category-section");
        section.appendChild(el("h2", "category-title", cat.titulo));
        const grid = el("div", "cards-grid");

        cat.items.forEach(item => {
            const a = el("a", "link-card" + (item.featured ? " featured" : ""));
            a.href = item.url;
            a.target = "_blank";
            a.rel = "noopener noreferrer";

            a.appendChild(el("div", "card-icon", item.icon));

            const content = el("div", "card-content");
            const header = el("div", "card-header");
            header.appendChild(el("span", "card-title", item.titulo));
            header.appendChild(el("span", "card-tag", item.tag));
            content.appendChild(header);
            content.appendChild(el("p", "card-desc", item.desc));
            a.appendChild(content);

            grid.appendChild(a);
        });

        section.appendChild(grid);
        cont.appendChild(section);
    });

    const social = document.getElementById("social-container");
    social.innerHTML = "";
    SOCIALS.forEach(s => {
        const a = el("a", "social-btn", s.nombre);
        a.href = s.url;
        a.target = "_blank";
        a.rel = "noopener noreferrer";
        social.appendChild(a);
    });
}

// ===== Inicio =====
(function init() {
    const selector = document.getElementById("language-selector");
    let saved = null;
    try {
        saved = localStorage.getItem("volpsound_lang");
    } catch (e) {}

    const browserLang = (navigator.language || "en").slice(0, 2).toLowerCase();
    const initial = saved && T[saved] ? saved : (T[browserLang] ? browserLang : "en");

    selector.value = initial;
    render(initial);

    selector.addEventListener("change", e => {
        const chosen = e.target.value;
        try {
            localStorage.setItem("volpsound_lang", chosen);
        } catch (err) {}
        render(chosen);
    });
})();
