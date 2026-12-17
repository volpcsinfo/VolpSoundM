# -*- coding: utf-8 -*-
"""Contenido de las guías SEO de VolpSound (3 artículos x 4 idiomas: en, es, de, ja).

Cada artículo: title, desc, h1, intro, secs=[(h2, [párrafos], [viñetas])].
Los slugs, campañas UTM y productos de Gumroad se definen en GUIDE_META.
"""

GUIDE_LANGS = ["en", "es", "de", "ja"]
GUIDE_DATE = "2026-12-16"

# slug -> campaña UTM, clave de Gumroad en URLS, clave del título/desc del producto en T
GUIDE_META = {
    "pink-vs-brown-noise-tinnitus": {"utm": "pink_vs_brown", "gum": "gUltimate", "pt": "pUltimate", "pd": "dUltimate"},
    "tinnitus-pitch-frequency-at-home": {"utm": "tinnitus_pitch", "gum": "gNotchExt", "pt": "pNotchExt", "pd": "dNotchExt"},
    "notched-noise-tinnitus-relief": {"utm": "notched_noise", "gum": "gHighFreq", "pt": "pHighFreq", "pd": "dHighFreq"},
}
GUIDE_SLUGS = list(GUIDE_META.keys())

UI = {
    "en": {
        "home": "← VolpSound home", "published": "Published December 16, 2026",
        "readIn": "Read this guide in:", "ctaH": "Listen and download",
        "ctaP": "Try the sounds mentioned in this guide:", "apple": "Listen on Apple Music",
        "gum": "Get the WAV pack on Gumroad", "discH": "Important",
        "disc": "VolpSound audio is intended for listening, relaxation and sound masking. It is not a medical device and does not replace a professional medical or audiological evaluation. If your tinnitus started suddenly, affects only one ear, pulses with your heartbeat, or comes with hearing loss or dizziness, see a doctor promptly.",
        "more": "More guides", "homeSec": "📚 Tinnitus Sound Guides", "read": "Read guide",
    },
    "es": {
        "home": "← Inicio de VolpSound", "published": "Publicado el 16 de diciembre de 2026",
        "readIn": "Lee esta guía en:", "ctaH": "Escucha y descarga",
        "ctaP": "Prueba los sonidos que menciona esta guía:", "apple": "Escuchar en Apple Music",
        "gum": "Conseguir el pack WAV en Gumroad", "discH": "Importante",
        "disc": "El audio de VolpSound está pensado para escuchar, relajarse y enmascarar sonidos. No es un dispositivo médico ni sustituye una valoración médica o audiológica profesional. Si tu tinnitus apareció de repente, afecta a un solo oído, late al ritmo del pulso o viene con pérdida de audición o mareos, consulta a un médico cuanto antes.",
        "more": "Más guías", "homeSec": "📚 Guías de sonido para tinnitus", "read": "Leer guía",
    },
    "de": {
        "home": "← VolpSound Startseite", "published": "Veröffentlicht am 16. Dezember 2026",
        "readIn": "Diese Anleitung lesen auf:", "ctaH": "Anhören und herunterladen",
        "ctaP": "Probiere die in diesem Ratgeber genannten Klänge aus:", "apple": "Auf Apple Music anhören",
        "gum": "WAV-Paket bei Gumroad holen", "discH": "Wichtig",
        "disc": "VolpSound-Audio dient zum Zuhören, zur Entspannung und zur Klangmaskierung. Es ist kein Medizinprodukt und ersetzt keine ärztliche oder audiologische Untersuchung. Wenn dein Tinnitus plötzlich aufgetreten ist, nur ein Ohr betrifft, im Herzschlag pulsiert oder mit Hörverlust oder Schwindel einhergeht, suche bitte zeitnah einen Arzt auf.",
        "more": "Weitere Ratgeber", "homeSec": "📚 Klang-Ratgeber bei Tinnitus", "read": "Ratgeber lesen",
    },
    "ja": {
        "home": "← VolpSound ホーム", "published": "2026年12月16日公開",
        "readIn": "このガイドを他の言語で読む：", "ctaH": "聴く・ダウンロードする",
        "ctaP": "このガイドで紹介した音を試してみましょう：", "apple": "Apple Musicで聴く",
        "gum": "GumroadでWAVパックを入手", "discH": "ご注意",
        "disc": "VolpSoundの音源は、リスニング、リラックス、音によるマスキングを目的としたものです。医療機器ではなく、医師や聴覚専門家による診察の代わりにはなりません。耳鳴りが突然始まった場合、片耳だけの場合、拍動のように聞こえる場合、難聴やめまいを伴う場合は、早めに医療機関を受診してください。",
        "more": "ほかのガイド", "homeSec": "📚 耳鳴りサウンドガイド", "read": "ガイドを読む",
    },
}

A = {}

# ───────────────────────── ENGLISH ─────────────────────────
A["en"] = {
 "pink-vs-brown-noise-tinnitus": {
  "title": "Pink Noise vs. Brown Noise for High-Frequency Tinnitus | VolpSound",
  "desc": "How pink and brown noise differ, which one tends to suit high-pitched ringing, and a simple way to test them safely at home.",
  "h1": "Pink Noise vs. Brown Noise for High-Frequency Tinnitus",
  "intro": "Pink noise spreads its energy evenly across each octave and sounds smooth through the mids and highs. Brown noise piles its energy into the low end and sounds deeper and warmer. For high-pitched ringing, many listeners find pink or filtered soundscapes easier to live with than harsh, unfiltered treble. Here is how to tell the difference and choose.",
  "secs": [
   ("What actually differs", [
     "Noise \"colors\" describe how energy is distributed across frequencies. White noise has equal energy per hertz, so it sounds bright and hissy. Pink noise falls by about 3 dB per octave, which gives equal energy in every octave and a more natural, rain-like balance. Brown noise falls by about 6 dB per octave, so it is dominated by low frequencies and sounds like a distant waterfall or a low rumble."], []),
   ("Which one suits high-pitched tinnitus?", [
     "Sound masking works best when the masking sound overlaps the pitch you want to cover. A high-pitched tone has more in common with white or pink noise, which carry energy up high, than with brown noise, which has very little up there. Brown noise can still help by covering low room rumble and feeling relaxing at bedtime, even if it does not mask the ringing itself.",
     "There is no universal winner. Responses to sound therapy vary a lot between people, and the evidence for any single noise color is mixed. Treat the options below as a way to find what is comfortable for you, not as a treatment."], []),
   ("How to test them at home", [], [
     "Start at a very low volume and raise it only until the noise just blends with your tinnitus. It should never be louder than the ringing.",
     "Listen to each noise color for 10 to 15 minutes with the same volume and the same headphones or speaker.",
     "Note which one feels calmer, which one tires you, and which one you forget about fastest.",
     "For sleep, prefer a speaker at low volume over earbuds, and use a timer if possible.",
     "Repeat on another day. Tinnitus changes with stress, sleep and noise exposure, so one session is not a verdict."]),
   ("Keep listening safe", [
     "Loud masking can cause listening fatigue and may irritate tinnitus. Take breaks, keep the level comfortable, and stop if the ringing gets louder afterwards."], []),
  ],
 },
 "tinnitus-pitch-frequency-at-home": {
  "title": "How to Find Your Tinnitus Pitch Frequency at Home | VolpSound",
  "desc": "A careful step-by-step method to estimate the approximate pitch of your tinnitus at home, plus the limits of doing it without an audiologist.",
  "h1": "How to Find Your Tinnitus Pitch Frequency at Home",
  "intro": "You can get a rough idea of your tinnitus pitch at home by comparing pure tones slowly, in a quiet room, at a low and comfortable volume. The result is only approximate, but it helps you choose masking sounds and frequency ranges to explore. Keep sessions short so your ears do not fatigue.",
  "secs": [
   ("What you need", [], [
     "A quiet room and a pair of decent headphones you already use.",
     "A tone generator (a free web tool or app) that lets you set a frequency in hertz.",
     "A notepad, and about ten minutes."]),
   ("Step by step", [], [
     "Set the volume very low, lower than you think you need. Raise it only until the tone is just audible.",
     "Play pure tones at 1 kHz, 2 kHz, 4 kHz, 8 kHz and 10 kHz, a few seconds each with pauses between them. Note which one sounds closest to your tinnitus.",
     "Narrow it down. If 8 kHz is closest, try 6, 7, 9 and 10 kHz and pick the best match.",
     "Check for octave confusion by comparing your best match with the tone one octave above and one octave below. It is easy to pick the wrong octave.",
     "Note the quality of the sound. A pure whistle is tonal; hissing or buzzing is more broadband and does not have a single pitch.",
     "Repeat on two or three different days and write down the range, not a single number."]),
   ("Limits of doing it at home", [
     "Consumer headphones lose accuracy at very high frequencies, so results above roughly 10 to 12 kHz are less reliable. Tinnitus pitch can also shift from day to day, and hearing loss in the same region can make matching harder.",
     "An audiologist can combine pitch matching with an audiogram, which is far more reliable. If your tinnitus is new, bothersome, or comes with hearing changes, book a hearing test."], []),
   ("What to do with the result", [
     "Use your range as a starting point: pick soft soundscapes with energy near that region, or explore notched audio centered around it. Our extended collection covers 4.0 kHz to 12.0 kHz so you can try neighboring bands."], []),
  ],
 },
 "notched-noise-tinnitus-relief": {
  "title": "Notched Noise for Tinnitus: How High-Frequency Filtering Works | VolpSound",
  "desc": "What notched sound is, how a filter at 11.5 kHz or 12.0 kHz is meant to work, what research says, and how to listen to it responsibly.",
  "h1": "Notched Noise for Tinnitus Relief: How High-Frequency Filtering Works",
  "intro": "Notched audio removes or strongly reduces the energy in a narrow band around a target frequency while leaving the surrounding sound in place. For people with a high-pitched tone, such as around 11.5 kHz to 12.0 kHz, the goal is to avoid feeding that exact region while still giving the ear a full, pleasant sound to listen to.",
  "secs": [
   ("How a notch filter works", [
     "A notch filter is a very narrow dip in the spectrum. Everything below and above the dip is still audible, but the band centered on your tinnitus pitch is attenuated. In notched sound therapy the notch is usually placed at or near the tinnitus pitch, and it can be applied to noise, music or ambient loops."], []),
   ("What the research says", [
     "The idea is that reducing stimulation of the nerve cells tuned to the tinnitus frequency may, over time, change how the brain responds to that frequency. Early studies with tailor-made notched music reported lower perceived loudness for some listeners. Later and larger trials have been mixed, and notched sound is not a proven cure. It tends to be discussed for tonal tinnitus, where a clear pitch can be identified."], []),
   ("Why the frequency match matters", [
     "A notch that misses your pitch does little. That is why many people first estimate their pitch, then choose a band close to it. High-frequency packs focus on 11.5 kHz and 12.0 kHz for people who hear a very high whistle. If your tinnitus is lower, a collection covering 4.0 kHz to 12.0 kHz gives you more options."], []),
   ("How to listen responsibly", [], [
     "Keep the volume comfortable and below the level of your tinnitus.",
     "Use headphones or speakers that reproduce high frequencies cleanly.",
     "Listen in regular sessions over several weeks and note how you feel, rather than judging a single evening.",
     "Uncompressed WAV files keep the filtered band clean and loop without gaps, which is useful for offline listening. Apple Music is convenient for everyday streaming."]),
  ],
 },
}

# ───────────────────────── ESPAÑOL ─────────────────────────
A["es"] = {
 "pink-vs-brown-noise-tinnitus": {
  "title": "Ruido rosa vs. ruido marrón para tinnitus o pitidos agudos | VolpSound",
  "desc": "Diferencias entre ruido rosa y marrón, cuál suele encajar mejor con pitidos agudos y cómo probarlos de forma segura en casa.",
  "h1": "Ruido rosa vs. ruido marrón para tinnitus o pitidos agudos",
  "intro": "El ruido rosa reparte su energía de forma equilibrada por octava y suena suave en medios y agudos. El ruido marrón concentra la energía en los graves y suena más profundo y cálido. Para pitidos agudos, muchas personas toleran mejor el ruido rosa o los paisajes sonoros filtrados que un agudo áspero y sin filtrar. Así se distinguen y así se elige.",
  "secs": [
   ("Qué los diferencia", [
     "Los \"colores\" del ruido describen cómo se reparte la energía entre frecuencias. El ruido blanco tiene la misma energía por hercio, así que suena brillante y siseante. El ruido rosa cae unos 3 dB por octava, lo que da la misma energía en cada octava y un equilibrio más natural, parecido a la lluvia. El ruido marrón cae unos 6 dB por octava: domina el grave y recuerda a una cascada lejana o a un retumbar suave."], []),
   ("¿Cuál encaja mejor con un pitido agudo?", [
     "El enmascaramiento funciona mejor cuando el sonido que usas se solapa con el tono que quieres cubrir. Un tono agudo comparte más contenido con el ruido blanco o rosa, que tienen energía en los agudos, que con el marrón, que casi no tiene. Aun así, el ruido marrón puede ayudar a tapar el retumbar de fondo de la habitación y resultar relajante al dormir, aunque no enmascare el pitido en sí.",
     "No hay un ganador universal. La respuesta a la terapia sonora varía mucho entre personas y la evidencia sobre cada color de ruido es mixta. Úsalo para descubrir qué te resulta cómodo, no como un tratamiento."], []),
   ("Cómo probarlos en casa", [], [
     "Empieza con un volumen muy bajo y súbelo solo hasta que el ruido se mezcle con tu tinnitus. Nunca debe superar al pitido.",
     "Escucha cada color de ruido entre 10 y 15 minutos, con el mismo volumen y los mismos auriculares o altavoz.",
     "Anota cuál te calma más, cuál te cansa y cuál olvidas antes.",
     "Para dormir, es preferible un altavoz a volumen bajo antes que auriculares de botón, y usar un temporizador si es posible.",
     "Repite otro día. El tinnitus cambia con el estrés, el sueño y la exposición al ruido, así que una sola sesión no decide nada."]),
   ("Escucha de forma segura", [
     "Un enmascaramiento alto puede causar fatiga auditiva e incluso irritar el tinnitus. Haz pausas, mantén un nivel cómodo y para si el pitido sube después de escuchar."], []),
  ],
 },
 "tinnitus-pitch-frequency-at-home": {
  "title": "Cómo estimar en casa la frecuencia aproximada de tu tinnitus | VolpSound",
  "desc": "Método paso a paso y con cautela para estimar el tono aproximado de tu tinnitus en casa, y los límites de hacerlo sin audiólogo.",
  "h1": "Cómo estimar en casa la frecuencia aproximada de tu tinnitus",
  "intro": "Puedes hacerte una idea del tono de tu tinnitus en casa comparando tonos puros con calma, en una habitación silenciosa y a un volumen bajo y cómodo. El resultado es solo aproximado, pero te ayuda a elegir sonidos de enmascaramiento y rangos de frecuencia que explorar. Mantén las sesiones cortas para no fatigar el oído.",
  "secs": [
   ("Qué necesitas", [], [
     "Una habitación silenciosa y unos auriculares decentes que ya uses.",
     "Un generador de tonos (una web o app gratuita) que permita fijar la frecuencia en hercios.",
     "Libreta y unos diez minutos."]),
   ("Paso a paso", [], [
     "Pon el volumen muy bajo, más bajo de lo que crees necesario. Súbelo solo hasta que el tono apenas se oiga.",
     "Reproduce tonos puros de 1 kHz, 2 kHz, 4 kHz, 8 kHz y 10 kHz, unos segundos cada uno con pausas. Anota cuál se parece más a tu tinnitus.",
     "Afina. Si el más cercano es 8 kHz, prueba 6, 7, 9 y 10 kHz y elige el mejor.",
     "Comprueba la confusión de octava comparando tu mejor tono con el de una octava por encima y otra por debajo. Es fácil elegir la octava equivocada.",
     "Fíjate en la calidad del sonido. Un silbido puro es tonal; un siseo o zumbido es más de banda ancha y no tiene un único tono.",
     "Repite en dos o tres días distintos y apunta un rango, no un solo número."]),
   ("Límites de hacerlo en casa", [
     "Los auriculares comunes pierden precisión en frecuencias muy altas, así que los resultados por encima de unos 10 a 12 kHz son menos fiables. El tono del tinnitus también puede variar de un día a otro, y una pérdida auditiva en esa zona dificulta la comparación.",
     "Un audiólogo combina el ajuste de tono con una audiometría, que es mucho más fiable. Si tu tinnitus es reciente, te molesta o viene con cambios en la audición, pide una prueba auditiva."], []),
   ("Qué hacer con el resultado", [
     "Usa tu rango como punto de partida: elige paisajes sonoros suaves con energía en esa zona o explora audio con filtro notch centrado cerca. Nuestra colección extendida cubre de 4.0 kHz a 12.0 kHz para que pruebes bandas vecinas."], []),
  ],
 },
 "notched-noise-tinnitus-relief": {
  "title": "Ruido con filtro notch para tinnitus: qué es y cuándo elegir packs de alta frecuencia | VolpSound",
  "desc": "Qué es el sonido con filtro notch, cómo se supone que funciona un filtro a 11.5 kHz o 12.0 kHz, qué dice la investigación y cómo escucharlo con responsabilidad.",
  "h1": "Ruido con filtro notch para tinnitus: qué es y cuándo elegir packs de alta frecuencia",
  "intro": "El audio notched atenúa o elimina la energía en una banda estrecha alrededor de una frecuencia objetivo y deja el sonido de alrededor intacto. Para quien percibe un tono muy agudo, por ejemplo entre 11.5 kHz y 12.0 kHz, la idea es no alimentar justo esa zona y aun así ofrecer al oído un sonido completo y agradable.",
  "secs": [
   ("Cómo funciona un filtro notch", [
     "Un filtro notch es una muesca muy estrecha en el espectro. Todo lo que queda por debajo y por encima se sigue oyendo, pero la banda centrada en el tono de tu tinnitus se atenúa. En la terapia sonora notched la muesca se coloca en o cerca del tono del tinnitus y puede aplicarse a ruido, música o bucles ambientales."], []),
   ("Qué dice la investigación", [
     "La idea es que reducir la estimulación de las células nerviosas sintonizadas con la frecuencia del tinnitus podría, con el tiempo, cambiar cómo responde el cerebro a esa frecuencia. Los primeros estudios con música notched a medida describieron menor volumen percibido en algunas personas. Ensayos posteriores y más grandes han dado resultados mixtos, y el sonido notched no es una cura probada. Suele plantearse para tinnitus tonal, en el que se identifica un tono claro."], []),
   ("Por qué importa acertar con la frecuencia", [
     "Una muesca que no coincide con tu tono sirve de poco. Por eso muchas personas primero estiman su tono y luego eligen una banda cercana. Los packs de alta frecuencia se centran en 11.5 kHz y 12.0 kHz para quien oye un silbido muy agudo. Si tu tinnitus es más grave, una colección de 4.0 kHz a 12.0 kHz te da más opciones."], []),
   ("Cómo escucharlo con responsabilidad", [], [
     "Mantén un volumen cómodo y por debajo del nivel de tu tinnitus.",
     "Usa auriculares o altavoces que reproduzcan bien los agudos.",
     "Escucha en sesiones regulares durante varias semanas y anota cómo te sientes, en lugar de juzgar una sola noche.",
     "Los archivos WAV sin compresión mantienen limpia la banda filtrada y se repiten sin cortes, útil para escuchar sin conexión. Apple Music es cómodo para el streaming diario."]),
  ],
 },
}

# ───────────────────────── DEUTSCH ─────────────────────────
A["de"] = {
 "pink-vs-brown-noise-tinnitus": {
  "title": "Rosa Rauschen vs. Braunes Rauschen bei hochfrequentem Tinnitus | VolpSound",
  "desc": "Wie sich rosa und braunes Rauschen unterscheiden, was bei hohen Tönen oft besser passt und wie du beides zu Hause sicher testest.",
  "h1": "Rosa Rauschen vs. Braunes Rauschen bei hochfrequentem Tinnitus",
  "intro": "Rosa Rauschen verteilt seine Energie gleichmäßig über die Oktaven und klingt in Mitten und Höhen angenehm. Braunes Rauschen betont die Tiefen und klingt wärmer und dunkler. Bei hohen Tönen empfinden viele rosa oder gefilterte Klangkulissen als angenehmer als schrille, ungefilterte Höhen. So erkennst du die Unterschiede und findest deine Wahl.",
  "secs": [
   ("Was die Unterschiede sind", [
     "Rauschfarben beschreiben, wie sich die Energie auf die Frequenzen verteilt. Weißes Rauschen hat gleich viel Energie pro Hertz und klingt hell und zischend. Rosa Rauschen fällt um etwa 3 dB pro Oktave ab, hat also in jeder Oktave gleich viel Energie und klingt natürlicher, ähnlich wie Regen. Braunes Rauschen fällt um etwa 6 dB pro Oktave ab, wird von den Tiefen dominiert und erinnert an einen fernen Wasserfall oder ein dumpfes Grollen."], []),
   ("Was passt zu hohen Tönen?", [
     "Maskierung funktioniert am besten, wenn sich das Rauschen mit der Tonhöhe überschneidet, die du abdecken willst. Ein hoher Ton hat mehr mit weißem oder rosa Rauschen gemeinsam, die Energie in den Höhen haben, als mit braunem Rauschen, das dort kaum etwas bietet. Braunes Rauschen kann trotzdem helfen, tiefes Raumgrollen zu überdecken, und abends entspannend wirken, auch wenn es das Pfeifen selbst nicht maskiert.",
     "Einen universellen Gewinner gibt es nicht. Die Reaktion auf Klangtherapie ist von Mensch zu Mensch sehr verschieden, und die Belege für einzelne Rauschfarben sind gemischt. Nutze die Tipps, um herauszufinden, was für dich angenehm ist, nicht als Behandlung."], []),
   ("So testest du es zu Hause", [], [
     "Beginne mit sehr geringer Lautstärke und erhöhe sie nur so weit, bis das Rauschen mit dem Tinnitus verschmilzt. Es darf nie lauter sein als der Ton.",
     "Höre jede Rauschfarbe 10 bis 15 Minuten, mit gleicher Lautstärke und denselben Kopfhörern oder Lautsprechern.",
     "Notiere, welche beruhigt, welche ermüdet und welche du am schnellsten vergisst.",
     "Zum Einschlafen ist ein Lautsprecher bei niedriger Lautstärke besser als In-Ear-Kopfhörer, möglichst mit Timer.",
     "Wiederhole den Test an einem anderen Tag. Tinnitus schwankt mit Stress, Schlaf und Lärmbelastung, eine Sitzung entscheidet nichts."]),
   ("Sicher hören", [
     "Zu lautes Maskieren kann Hörermüdung verursachen und den Tinnitus reizen. Mach Pausen, halte den Pegel angenehm und beende die Sitzung, wenn das Pfeifen danach lauter ist."], []),
  ],
 },
 "tinnitus-pitch-frequency-at-home": {
  "title": "Tinnitus-Frequenz zu Hause grob bestimmen: Schritt für Schritt | VolpSound",
  "desc": "Eine vorsichtige Schritt-für-Schritt-Methode, um die ungefähre Tonhöhe deines Tinnitus zu Hause zu schätzen, samt Grenzen ohne Audiologen.",
  "h1": "Tinnitus-Frequenz zu Hause grob bestimmen: Schritt für Schritt",
  "intro": "Die ungefähre Tonhöhe deines Tinnitus kannst du zu Hause herausfinden, indem du in ruhiger Umgebung bei niedriger, angenehmer Lautstärke reine Töne langsam vergleichst. Das Ergebnis ist nur eine Näherung, hilft aber bei der Auswahl passender Klangkulissen und Frequenzbereiche. Halte die Sitzungen kurz, damit die Ohren nicht ermüden.",
  "secs": [
   ("Was du brauchst", [], [
     "Einen ruhigen Raum und brauchbare Kopfhörer, die du ohnehin nutzt.",
     "Einen Tongenerator (kostenlose Webseite oder App), bei dem du die Frequenz in Hertz einstellen kannst.",
     "Notizblock und etwa zehn Minuten Zeit."]),
   ("Schritt für Schritt", [], [
     "Stelle die Lautstärke sehr niedrig ein, niedriger als du denkst. Erhöhe sie nur, bis der Ton gerade hörbar ist.",
     "Spiele reine Töne bei 1 kHz, 2 kHz, 4 kHz, 8 kHz und 10 kHz ab, jeweils einige Sekunden mit Pausen. Notiere, welcher deinem Tinnitus am ähnlichsten klingt.",
     "Grenze ein. Ist 8 kHz am nächsten, probiere 6, 7, 9 und 10 kHz und wähle den besten Treffer.",
     "Prüfe auf Oktavverwechslung, indem du deinen besten Treffer mit dem Ton eine Oktave höher und tiefer vergleichst. Die falsche Oktave ist schnell gewählt.",
     "Achte auf die Klangqualität. Ein reines Pfeifen ist tonal, Zischen oder Brummen ist eher breitbandig und hat keine einzelne Tonhöhe.",
     "Wiederhole das an zwei oder drei verschiedenen Tagen und notiere einen Bereich statt einer einzelnen Zahl."]),
   ("Grenzen der Methode zu Hause", [
     "Handelsübliche Kopfhörer werden bei sehr hohen Frequenzen ungenauer, daher sind Ergebnisse oberhalb von etwa 10 bis 12 kHz weniger verlässlich. Die Tonhöhe des Tinnitus kann außerdem von Tag zu Tag schwanken, und ein Hörverlust in diesem Bereich erschwert den Vergleich.",
     "Ein Audiologe kombiniert die Tonhöhenbestimmung mit einem Audiogramm, was deutlich zuverlässiger ist. Wenn dein Tinnitus neu ist, belastet oder mit Hörveränderungen einhergeht, vereinbare einen Hörtest."], []),
   ("Was du mit dem Ergebnis machst", [
     "Nutze deinen Bereich als Ausgangspunkt: Wähle sanfte Klangkulissen mit Energie in dieser Region oder probiere Notched-Audio, das darum herum zentriert ist. Unsere erweiterte Kollektion deckt 4,0 kHz bis 12,0 kHz ab, sodass du benachbarte Bänder testen kannst."], []),
  ],
 },
 "notched-noise-tinnitus-relief": {
  "title": "Notched Noise bei Tinnitus: Was Kerbfilter im Hochtonbereich bewirken | VolpSound",
  "desc": "Was Notched-Audio ist, wie ein Kerbfilter bei 11,5 kHz oder 12,0 kHz gedacht ist, was die Forschung sagt und wie du verantwortungsvoll hörst.",
  "h1": "Notched Noise bei Tinnitus: Was Kerbfilter im Hochtonbereich bewirken",
  "intro": "Notched-Audio senkt gezielt die Energie in einem schmalen Band um eine Zielfrequenz ab oder entfernt sie, während der umgebende Klang erhalten bleibt. Für Menschen mit einem sehr hohen Ton, etwa im Bereich 11,5 kHz bis 12,0 kHz, soll damit genau diese Region nicht zusätzlich angeregt werden, während das Ohr trotzdem einen vollen, angenehmen Klang hört.",
  "secs": [
   ("So funktioniert ein Kerbfilter", [
     "Ein Kerbfilter (Notch) ist eine sehr schmale Senke im Spektrum. Alles darunter und darüber bleibt hörbar, aber das Band um deine Tinnitus-Tonhöhe wird abgesenkt. In der Notched-Klangtherapie liegt die Kerbe an oder nahe der Tinnitus-Tonhöhe und kann auf Rauschen, Musik oder Ambient-Loops angewendet werden."], []),
   ("Was die Forschung sagt", [
     "Die Idee: Wird die Stimulation der Nervenzellen reduziert, die auf die Tinnitus-Frequenz abgestimmt sind, könnte sich mit der Zeit verändern, wie das Gehirn auf diese Frequenz reagiert. Frühe Studien mit maßgeschneiderter Notched-Musik berichteten bei einigen Hörern von geringerer wahrgenommener Lautstärke. Spätere, größere Studien fielen gemischt aus, und Notched-Klang ist kein bewiesenes Heilmittel. Er wird meist bei tonalem Tinnitus diskutiert, bei dem sich eine klare Tonhöhe bestimmen lässt."], []),
   ("Warum die passende Frequenz zählt", [
     "Eine Kerbe, die deine Tonhöhe verfehlt, bringt wenig. Deshalb schätzen viele zuerst ihre Tonhöhe und wählen dann ein nahes Band. Die Hochfrequenz-Pakete konzentrieren sich auf 11,5 kHz und 12,0 kHz für Menschen mit sehr hohem Pfeifen. Liegt dein Tinnitus tiefer, bietet eine Kollektion von 4,0 kHz bis 12,0 kHz mehr Auswahl."], []),
   ("Verantwortungsvoll hören", [], [
     "Halte die Lautstärke angenehm und unterhalb des Tinnitus-Pegels.",
     "Nutze Kopfhörer oder Lautsprecher, die hohe Frequenzen sauber wiedergeben.",
     "Höre regelmäßig über mehrere Wochen und notiere dein Befinden, statt einen einzelnen Abend zu bewerten.",
     "Unkomprimierte WAV-Dateien halten das gefilterte Band sauber und lassen sich lückenlos wiederholen, praktisch für den Offline-Einsatz. Apple Music eignet sich für das tägliche Streaming."]),
  ],
 },
}

# ───────────────────────── 日本語 ─────────────────────────
A["ja"] = {
 "pink-vs-brown-noise-tinnitus": {
  "title": "高音域の耳鳴り対策におけるピンクノイズとブラウンノイズの違い | VolpSound",
  "desc": "ピンクノイズとブラウンノイズの違い、高音の耳鳴りにどちらが合いやすいか、自宅で安全に試す方法を解説します。",
  "h1": "高音域の耳鳴り対策におけるピンクノイズとブラウンノイズの違い",
  "intro": "ピンクノイズはオクターブごとにエネルギーが均等で、中高音がなめらかに聞こえます。ブラウンノイズは低音にエネルギーが集中し、深くて温かい響きです。高い音の耳鳴りでは、刺さりやすい高音をそのまま聴くよりも、ピンクノイズやフィルターをかけたサウンドスケープのほうが楽だと感じる方が多いようです。違いと選び方をまとめます。",
  "secs": [
   ("何が違うのか", [
     "ノイズの「色」は、周波数ごとのエネルギー配分を表します。ホワイトノイズは1Hzあたりのエネルギーが等しく、明るくシャーという音になります。ピンクノイズは1オクターブごとに約3dB下がり、各オクターブのエネルギーが等しいため、雨のような自然なバランスです。ブラウンノイズは1オクターブごとに約6dB下がり、低音が支配的で、遠くの滝や低いゴロゴロ音のように聞こえます。"], []),
   ("高音の耳鳴りにはどちらが合うか", [
     "マスキングは、隠したい音の高さとノイズが重なるほど働きやすくなります。高い音の耳鳴りは、高音域にもエネルギーがあるホワイトノイズやピンクノイズのほうが、高音がほとんどないブラウンノイズより重なりやすいといえます。ただしブラウンノイズも、部屋の低いこもり音を覆い、就寝前に落ち着いて聴けるという点で役立つことがあります。",
     "誰にでも合う正解はありません。音響療法への反応は人によって大きく異なり、ノイズの色ごとの効果についての根拠も一定ではありません。治療としてではなく、自分に心地よい音を探す手段として試してください。"], []),
   ("自宅での試し方", [], [
     "ごく小さな音量から始め、ノイズが耳鳴りとちょうど混ざる程度までしか上げません。耳鳴りより大きくしないでください。",
     "同じ音量、同じヘッドホンまたはスピーカーで、色ごとに10〜15分ずつ聴きます。",
     "どれが落ち着くか、どれが疲れるか、どれがいちばん早く気にならなくなるかをメモします。",
     "就寝時はイヤホンよりも、小さな音量のスピーカーとタイマーの併用がおすすめです。",
     "別の日にも繰り返します。耳鳴りはストレス、睡眠、騒音への曝露で変わるため、一度の試聴では判断できません。"]),
   ("安全に聴くために", [
     "大きすぎるマスキング音は聴覚疲労の原因になり、耳鳴りを刺激することもあります。休憩をはさみ、心地よい音量を保ち、聴いたあとに耳鳴りが強くなる場合は中止してください。"], []),
  ],
 },
 "tinnitus-pitch-frequency-at-home": {
  "title": "自宅で耳鳴りの周波数帯を把握するためのシンプルな手順 | VolpSound",
  "desc": "自宅で耳鳴りのおおよその音の高さを推定する手順と、専門家なしで行う場合の限界を、慎重な方法で解説します。",
  "h1": "自宅で耳鳴りの周波数帯を把握するためのシンプルな手順",
  "intro": "静かな部屋で、小さく心地よい音量のまま純音をゆっくり聴き比べると、耳鳴りのおおよその音の高さを自宅で把握できます。あくまで目安ですが、マスキング音や試してみる周波数帯を選ぶ手がかりになります。耳を疲れさせないよう、1回の時間は短くしてください。",
  "secs": [
   ("用意するもの", [], [
     "静かな部屋と、普段使っているヘッドホン。",
     "周波数をHz単位で指定できるトーンジェネレーター（無料のWebツールやアプリ）。",
     "メモと約10分の時間。"]),
   ("手順", [], [
     "音量は、必要だと思うよりさらに小さく設定します。音がかろうじて聞こえる程度まで上げます。",
     "1kHz、2kHz、4kHz、8kHz、10kHzの純音を、間隔をあけて数秒ずつ再生し、耳鳴りにいちばん近いものをメモします。",
     "範囲を絞ります。8kHzが近ければ、6・7・9・10kHzを試して最も近いものを選びます。",
     "オクターブの取り違えを確認します。最も近い音を、1オクターブ上と下の音と聴き比べます。間違ったオクターブを選びやすいためです。",
     "音の質にも注目します。澄んだ笛のような音は音程がはっきりしており、シャーやブーという音は広い帯域にまたがり、単一の高さを持ちません。",
     "2〜3日に分けて繰り返し、1つの数値ではなく範囲として記録します。"]),
   ("自宅で行う場合の限界", [
     "一般的なヘッドホンは非常に高い周波数で精度が落ちるため、約10〜12kHzを超える結果は信頼性が下がります。耳鳴りの音の高さは日によって変わることもあり、その帯域に難聴があると比較が難しくなります。",
     "聴覚の専門家は、ピッチマッチと聴力検査（オージオグラム）を組み合わせて行うため、はるかに信頼できます。耳鳴りが新しく始まった場合や、つらい場合、聞こえに変化がある場合は、聴力検査を受けてください。"], []),
   ("結果の活かし方", [
     "得られた範囲を出発点にして、その付近にエネルギーのあるやわらかなサウンドスケープを選んだり、その周辺に中心を置いたノッチ加工音源を試したりします。当社の拡張コレクションは4.0kHz〜12.0kHzをカバーしているので、隣り合う帯域も試せます。"], []),
  ],
 },
 "notched-noise-tinnitus-relief": {
  "title": "ノッチドノイズとは？高周波帯（11.5kHz〜12.0kHz）向けサウンドの特徴 | VolpSound",
  "desc": "ノッチ加工音源とは何か、11.5kHzや12.0kHzのフィルターの考え方、研究で分かっていること、責任ある聴き方を解説します。",
  "h1": "ノッチドノイズとは？高周波帯（11.5kHz〜12.0kHz）向けサウンドの特徴",
  "intro": "ノッチ加工音源は、目標とする周波数付近の狭い帯域のエネルギーを弱めたり取り除いたりし、その周囲の音はそのまま残します。11.5kHz〜12.0kHz前後のとても高い音が聞こえる方にとっては、その帯域を刺激しないようにしつつ、耳には豊かで心地よい音を聴かせることが目的です。",
  "secs": [
   ("ノッチフィルターの仕組み", [
     "ノッチフィルターは、周波数スペクトルに作る非常に狭い谷です。その上下の音は聞こえたまま、耳鳴りの音の高さを中心とした帯域だけが弱められます。ノッチ式の音響療法では、耳鳴りの高さまたはその近くにノッチを置き、ノイズ、音楽、アンビエントループなどに適用します。"], []),
   ("研究で分かっていること", [
     "耳鳴りの周波数に合わせて調整された神経細胞への刺激を減らすと、時間とともに脳がその周波数に反応する仕方が変わる可能性がある、という考え方です。オーダーメイドのノッチ音楽を使った初期の研究では、一部の人で感じられる音の大きさが下がったと報告されました。その後の大規模な試験では結果が一定せず、ノッチ音は確立された治療法ではありません。はっきりした音程を特定できる音調性の耳鳴りで検討されることが多い方法です。"], []),
   ("周波数の一致が重要な理由", [
     "ノッチが耳鳴りの高さから外れていると、ほとんど意味がありません。そのため、まず自分の音の高さを推定し、近い帯域を選ぶ方が多くいます。高周波パックは、非常に高い笛のような音が聞こえる方向けに11.5kHzと12.0kHzに焦点を当てています。耳鳴りがもっと低い場合は、4.0kHz〜12.0kHzをカバーするコレクションのほうが選択肢が広がります。"], []),
   ("責任ある聴き方", [], [
     "音量は心地よい範囲で、耳鳴りの音量より小さく保ちます。",
     "高音域をクリアに再生できるヘッドホンやスピーカーを使います。",
     "1晩だけで判断せず、数週間にわたり定期的に聴いて、体感の変化を記録します。",
     "非圧縮のWAVファイルは、フィルターをかけた帯域をきれいに保ち、途切れなくループ再生できるため、オフライン再生に向いています。日常のストリーミングにはApple Musicが便利です。"]),
  ],
 },
}


# ═════════════ ARTÍCULOS 4-6 ═════════════
GUIDE_META.update({
    "tinnitus-sleep-sound-therapy": {"utm": "tinnitus_sleep", "gum": "gLong", "pt": "pLong", "pd": "dLong"},
    "tinnitus-masking-volume-guide": {"utm": "masking_volume", "gum": "gClinical", "pt": "pClinical", "pd": "dClinical"},
    "wav-vs-streaming-tinnitus-sound": {"utm": "wav_vs_streaming", "gum": "gNotchExt", "pt": "pNotchExt", "pd": "dNotchExt"},
})
GUIDE_SLUGS[:] = list(GUIDE_META.keys())

_EXTRA_UI = {
    "en": {"yt": "Watch on YouTube", "hub": "Explore VolpSound"},
    "es": {"yt": "Ver en YouTube", "hub": "Explorar VolpSound"},
    "de": {"yt": "Auf YouTube ansehen", "hub": "VolpSound entdecken"},
    "ja": {"yt": "YouTubeで見る", "hub": "VolpSoundをもっと見る"},
}
for _c, _d in _EXTRA_UI.items():
    UI[_c].update(_d)

# ───────── EN ─────────
A["en"].update({
 "tinnitus-sleep-sound-therapy": {
  "title": "Sleeping With Tinnitus: How Sound Can Make the Night Easier | VolpSound",
  "desc": "Why tinnitus feels louder at bedtime, how to use soft background sound to sleep more comfortably, and the setup mistakes to avoid.",
  "h1": "Sleeping With Tinnitus: How Sound Can Make the Night Easier",
  "intro": "Tinnitus often feels louder at night because the room is quiet and nothing else competes for your attention. A soft, steady background sound makes the silence less sharp, so the ringing stands out less. It will not work the same for everyone, but it is one of the simplest things to try.",
  "secs": [
   ("Why bedtime is the hardest part", [
     "During the day, traffic, conversation and work keep your brain busy. At night those sounds fade, and attention drifts to the ringing. Worry about not sleeping then makes the tinnitus feel more intrusive, which makes sleep harder. Breaking that loop is the goal of bedtime sound."], []),
   ("Choosing a sound", [
     "Pick something smooth and steady, without sudden changes, voices or sharp peaks that could wake you. Many people like pink noise, rain, a gentle fan or a calm ambient pad. Seamless loops matter because an audible restart can pull you out of sleep. Try a few over several nights before deciding."], []),
   ("Setting it up", [], [
     "Keep the volume low, at or below the level of your tinnitus. It should feel like background, not a task.",
     "Use a bedside speaker or a pillow speaker rather than earbuds all night, which can be uncomfortable and are easy to roll onto.",
     "Decide between a timer and all-night play. Some people sleep better with a timer, others prefer continuous sound because waking in complete silence makes the ringing obvious.",
     "Keep the same sound for a week or two so your brain gets used to it as part of the bedtime routine."]),
   ("Habits that help", [
     "A regular sleep schedule, a dim and cool room, and a short wind-down such as slow breathing can all help. Cutting caffeine late in the day is also worth trying. If poor sleep or distress from tinnitus persists, talk to your doctor or an audiologist, since approaches such as counseling-based therapy can be offered."], []),
  ],
 },
 "tinnitus-masking-volume-guide": {
  "title": "How Loud Should Tinnitus Masking Sound Be? A Safe Volume Guide | VolpSound",
  "desc": "Learn the mixing point, why masking should never be louder than your tinnitus, and simple checks to keep sound therapy comfortable and safe.",
  "h1": "How Loud Should Tinnitus Masking Sound Be?",
  "intro": "The most common mistake with masking sound is turning it up too far. A good level blends with your tinnitus without drowning it out and never feels uncomfortable. Here is how to find that level and keep your ears safe.",
  "secs": [
   ("The mixing point", [
     "Sound therapy guidance often refers to the mixing point: the level where the external sound and your tinnitus just blend, so you can still faintly hear the ringing inside the sound. Staying at or just below that level lets your brain keep treating the tinnitus as a background signal instead of fighting it with loud noise."], []),
   ("Partial masking vs. total masking", [
     "Total masking covers the tinnitus completely and can feel like instant relief, but it needs higher volume and can make you rely on the sound. Partial masking keeps the ringing faintly audible and is generally gentler. Many people start with partial masking and adjust by how they feel."], []),
   ("How to find your level", [], [
     "Start with the volume at zero and raise it slowly until the sound begins to blend with the ringing.",
     "Stop there. If you are still unsure, lower it a little and wait a minute.",
     "Use the same device and headphones each time so the level is comparable.",
     "If someone nearby can clearly hear your headphones, it is too loud.",
     "Take breaks, and keep sessions moderate rather than very long at higher volume."]),
   ("Warning signs", [
     "If the ringing is louder after a session, your ears feel full or sore, or everyday sounds feel uncomfortably loud, stop and reduce the level next time. Persistent sound sensitivity or pain from normal sounds deserves a hearing evaluation. Masking sound should make listening easier, never become another source of strain."], []),
  ],
 },
 "wav-vs-streaming-tinnitus-sound": {
  "title": "WAV vs. Streaming for Tinnitus Sound Therapy: Which Should You Use? | VolpSound",
  "desc": "Uncompressed WAV, Apple Music, YouTube and Bluetooth compared for tinnitus sound therapy, with practical tips for clean high-frequency playback.",
  "h1": "WAV vs. Streaming for Tinnitus Sound Therapy",
  "intro": "Both have a place. Streaming is convenient and great for daily listening. Uncompressed WAV files are better when you want clean high frequencies, perfectly looping tracks and playback that does not depend on a connection. Which one is best depends on how you plan to listen.",
  "secs": [
   ("What compression changes", [
     "Streaming services usually send compressed audio, which discards some detail to save data. For everyday music this is hard to notice. For narrow filtered bands or very high frequencies, extra encoding steps can add artifacts or soften detail. WAV keeps the audio exactly as it was mastered."], []),
   ("Looping and gaps", [
     "Sound therapy often runs for hours. Local WAV files can be set to loop gaplessly in most players. Streaming apps may add tiny gaps or crossfades unless a gapless option is on, and free tiers can interrupt with ads."], []),
   ("The Bluetooth factor", [
     "Bluetooth headphones compress audio again, which can affect high frequencies. For notched or high-frequency content, wired headphones or a wired connection give the most faithful result. Bluetooth is fine for relaxed listening where precision matters less."], []),
   ("A simple way to choose", [], [
     "Use Apple Music, Spotify or YouTube for convenience, discovery and long relaxing sessions.",
     "Use WAV files for offline listening, gapless loops and precise high-frequency or notched content.",
     "Keep the same playback chain when comparing sounds, and always keep the volume comfortable."]),
  ],
 },
})

# ───────── ES ─────────
A["es"].update({
 "tinnitus-sleep-sound-therapy": {
  "title": "Dormir con tinnitus: cómo el sonido puede hacer la noche más fácil | VolpSound",
  "desc": "Por qué el tinnitus se nota más al acostarte, cómo usar un sonido suave de fondo para dormir mejor y qué errores evitar.",
  "h1": "Dormir con tinnitus: cómo el sonido puede hacer la noche más fácil",
  "intro": "El tinnitus suele notarse más por la noche porque la habitación está en silencio y nada más compite por tu atención. Un sonido de fondo suave y constante hace el silencio menos marcado y el pitido destaca menos. No funciona igual para todos, pero es de lo más sencillo que puedes probar.",
  "secs": [
   ("Por qué la hora de dormir es lo más difícil", [
     "De día, el tráfico, las conversaciones y el trabajo mantienen ocupada la mente. De noche esos sonidos desaparecen y la atención se desplaza al pitido. La preocupación por no dormir hace que el tinnitus parezca más intrusivo, y eso dificulta el sueño. El sonido nocturno busca romper ese círculo."], []),
   ("Cómo elegir el sonido", [
     "Elige algo suave y constante, sin cambios bruscos, voces ni picos que puedan despertarte. A muchas personas les gustan el ruido rosa, la lluvia, un ventilador suave o un ambiente tranquilo. Los bucles sin cortes importan, porque un reinicio audible puede sacarte del sueño. Prueba varios durante unas noches antes de decidir."], []),
   ("Cómo configurarlo", [], [
     "Mantén el volumen bajo, igual o por debajo del nivel de tu tinnitus. Debe sentirse como fondo, no como una tarea.",
     "Usa un altavoz en la mesita o un altavoz de almohada en lugar de auriculares de botón toda la noche, que pueden resultar incómodos y es fácil acostarse encima.",
     "Decide entre temporizador y reproducción toda la noche. Algunas personas duermen mejor con temporizador; otras prefieren sonido continuo porque despertar en silencio total hace evidente el pitido.",
     "Mantén el mismo sonido una o dos semanas para que el cerebro lo asocie a tu rutina de dormir."]),
   ("Hábitos que ayudan", [
     "Un horario de sueño regular, una habitación oscura y fresca y un breve rato de calma, como respirar despacio, ayudan. También vale la pena probar a evitar la cafeína por la tarde. Si el mal sueño o el malestar por el tinnitus persisten, habla con tu médico o un audiólogo, ya que existen enfoques como la terapia con asesoramiento."], []),
  ],
 },
 "tinnitus-masking-volume-guide": {
  "title": "¿Qué volumen debe tener el sonido para enmascarar el tinnitus? Guía segura | VolpSound",
  "desc": "Aprende qué es el punto de mezcla, por qué el enmascaramiento nunca debe superar tu tinnitus y cómo mantener la terapia de sonido cómoda y segura.",
  "h1": "¿Qué volumen debe tener el sonido para enmascarar el tinnitus?",
  "intro": "El error más común con el sonido de enmascaramiento es subirlo demasiado. Un buen nivel se mezcla con tu tinnitus sin taparlo del todo y nunca resulta incómodo. Así se encuentra ese nivel y se cuida el oído.",
  "secs": [
   ("El punto de mezcla", [
     "Las guías de terapia sonora hablan del punto de mezcla: el nivel en el que el sonido externo y tu tinnitus apenas se funden, de modo que aún percibes el pitido débilmente dentro del sonido. Mantenerte en ese nivel o un poco por debajo permite que el cerebro siga tratando el tinnitus como una señal de fondo en lugar de pelear contra él con ruido alto."], []),
   ("Enmascaramiento parcial y total", [
     "El enmascaramiento total tapa el tinnitus por completo y puede dar alivio inmediato, pero exige más volumen y puede crear dependencia del sonido. El parcial deja el pitido débilmente audible y suele ser más suave. Muchas personas empiezan con el parcial y ajustan según cómo se sienten."], []),
   ("Cómo encontrar tu nivel", [], [
     "Empieza con el volumen a cero y súbelo despacio hasta que el sonido empiece a mezclarse con el pitido.",
     "Detente ahí. Si dudas, bájalo un poco y espera un minuto.",
     "Usa el mismo dispositivo y los mismos auriculares cada vez para poder comparar.",
     "Si alguien cercano oye claramente tus auriculares, el volumen es demasiado alto.",
     "Haz pausas y prefiere sesiones moderadas a sesiones muy largas con volumen alto."]),
   ("Señales de alerta", [
     "Si el pitido suena más fuerte después de una sesión, notas el oído lleno o dolorido, o los sonidos cotidianos te resultan incómodamente fuertes, para y baja el nivel la próxima vez. Una sensibilidad persistente al sonido o dolor con sonidos normales merece una evaluación auditiva. El sonido de enmascaramiento debe facilitar la escucha, nunca añadir tensión."], []),
  ],
 },
 "wav-vs-streaming-tinnitus-sound": {
  "title": "WAV o streaming para terapia de sonido del tinnitus: cuál usar | VolpSound",
  "desc": "WAV sin compresión, Apple Music, YouTube y Bluetooth comparados para terapia de sonido, con consejos para una reproducción limpia de agudos.",
  "h1": "WAV o streaming para terapia de sonido del tinnitus",
  "intro": "Ambos tienen su lugar. El streaming es cómodo y ideal para escuchar a diario. Los archivos WAV sin compresión son mejores si quieres agudos limpios, pistas que se repiten sin cortes y reproducción que no dependa de la conexión. Cuál conviene depende de cómo vayas a escuchar.",
  "secs": [
   ("Qué cambia la compresión", [
     "Los servicios de streaming suelen enviar audio comprimido, que descarta parte del detalle para ahorrar datos. En música normal apenas se nota. En bandas filtradas estrechas o frecuencias muy altas, los pasos extra de codificación pueden añadir artefactos o suavizar el detalle. El WAV conserva el audio tal como se masterizó."], []),
   ("Bucles y cortes", [
     "La terapia de sonido suele durar horas. Los archivos WAV locales pueden repetirse sin cortes en la mayoría de reproductores. Las apps de streaming pueden añadir huecos o fundidos mínimos si no activas la opción sin pausas, y las cuentas gratuitas pueden interrumpir con anuncios."], []),
   ("El factor Bluetooth", [
     "Los auriculares Bluetooth vuelven a comprimir el audio, lo que puede afectar a los agudos. Para contenido notched o de alta frecuencia, unos auriculares con cable dan el resultado más fiel. El Bluetooth sirve para escucha relajada donde la precisión importa menos."], []),
   ("Una forma sencilla de elegir", [], [
     "Usa Apple Music, Spotify o YouTube por comodidad, para descubrir y para sesiones largas de relajación.",
     "Usa WAV para escuchar sin conexión, bucles sin cortes y contenido de alta frecuencia o notched con precisión.",
     "Mantén la misma cadena de reproducción al comparar sonidos y el volumen siempre cómodo."]),
  ],
 },
})

# ───────── DE ─────────
A["de"].update({
 "tinnitus-sleep-sound-therapy": {
  "title": "Schlafen mit Tinnitus: Wie Klang die Nacht erleichtern kann | VolpSound",
  "desc": "Warum Tinnitus abends lauter wirkt, wie leiser Hintergrundklang das Einschlafen erleichtert und welche Fehler du vermeiden solltest.",
  "h1": "Schlafen mit Tinnitus: Wie Klang die Nacht erleichtern kann",
  "intro": "Tinnitus wirkt nachts oft lauter, weil der Raum still ist und nichts anderes um deine Aufmerksamkeit konkurriert. Ein leiser, gleichmäßiger Hintergrundklang macht die Stille weniger scharf, und das Pfeifen fällt weniger auf. Nicht jeder profitiert gleich, aber es ist eines der einfachsten Dinge zum Ausprobieren.",
  "secs": [
   ("Warum das Zubettgehen am schwersten ist", [
     "Tagsüber halten Verkehr, Gespräche und Arbeit das Gehirn beschäftigt. Abends verschwinden diese Geräusche, und die Aufmerksamkeit wandert zum Pfeifen. Die Sorge, nicht zu schlafen, lässt den Tinnitus aufdringlicher wirken und erschwert den Schlaf. Klang zur Nacht soll diesen Kreislauf unterbrechen."], []),
   ("Den richtigen Klang wählen", [
     "Wähle etwas Weiches und Gleichmäßiges, ohne plötzliche Wechsel, Stimmen oder Spitzen, die dich wecken könnten. Viele mögen rosa Rauschen, Regen, einen sanften Ventilator oder ruhige Ambient-Flächen. Nahtlose Loops sind wichtig, denn ein hörbarer Neustart kann aus dem Schlaf reißen. Probiere mehrere Nächte lang verschiedene aus, bevor du dich entscheidest."], []),
   ("Die Einrichtung", [], [
     "Halte die Lautstärke niedrig, auf oder unter dem Pegel deines Tinnitus. Es soll Hintergrund sein, keine Aufgabe.",
     "Nutze einen Nachttisch- oder Kissenlautsprecher statt die ganze Nacht In-Ear-Kopfhörer, die unbequem sein können und auf denen man leicht liegt.",
     "Entscheide zwischen Timer und Dauerbetrieb. Manche schlafen mit Timer besser, andere bevorzugen durchgehenden Klang, weil Aufwachen in völliger Stille das Pfeifen deutlich macht.",
     "Bleibe ein bis zwei Wochen beim selben Klang, damit er Teil deiner Einschlafroutine wird."]),
   ("Gewohnheiten, die helfen", [
     "Ein regelmäßiger Schlafrhythmus, ein dunkles, kühles Zimmer und ein kurzes Runterkommen, etwa mit langsamer Atmung, können helfen. Auch weniger Koffein am späten Tag ist einen Versuch wert. Halten Schlafprobleme oder Belastung durch den Tinnitus an, sprich mit deinem Arzt oder einem Audiologen, denn es gibt etwa beratungsbasierte Therapieansätze."], []),
  ],
 },
 "tinnitus-masking-volume-guide": {
  "title": "Wie laut darf Tinnitus-Maskierung sein? Ratgeber für sichere Lautstärke | VolpSound",
  "desc": "Was der Mischpunkt ist, warum Maskierung nie lauter als dein Tinnitus sein sollte und wie du Klangtherapie angenehm und sicher hältst.",
  "h1": "Wie laut darf Tinnitus-Maskierung sein?",
  "intro": "Der häufigste Fehler bei Maskierungsklang ist, ihn zu laut zu stellen. Ein guter Pegel verschmilzt mit dem Tinnitus, ohne ihn völlig zu übertönen, und fühlt sich nie unangenehm an. So findest du diesen Pegel und schützt deine Ohren.",
  "secs": [
   ("Der Mischpunkt", [
     "In der Klangtherapie ist oft vom Mischpunkt die Rede: dem Pegel, bei dem äußerer Klang und Tinnitus gerade verschmelzen, sodass du das Pfeifen noch schwach im Klang hörst. Auf oder knapp unter diesem Pegel bleibt es für das Gehirn ein Hintergrundsignal, gegen das du nicht mit lautem Rauschen ankämpfen musst."], []),
   ("Teilmaskierung und Vollmaskierung", [
     "Vollmaskierung deckt den Tinnitus komplett ab und kann sofort Erleichterung bringen, braucht aber mehr Lautstärke und kann abhängig vom Klang machen. Teilmaskierung lässt das Pfeifen leise hörbar und ist meist schonender. Viele starten mit Teilmaskierung und passen nach Befinden an."], []),
   ("So findest du deinen Pegel", [], [
     "Beginne mit Lautstärke null und erhöhe langsam, bis der Klang mit dem Pfeifen zu verschmelzen beginnt.",
     "Höre dort auf. Bist du unsicher, senke etwas ab und warte eine Minute.",
     "Nutze jedes Mal dasselbe Gerät und dieselben Kopfhörer, damit der Pegel vergleichbar bleibt.",
     "Wenn jemand in der Nähe deine Kopfhörer deutlich hört, ist es zu laut.",
     "Mach Pausen und bevorzuge moderate Sitzungen statt sehr langer bei hoher Lautstärke."]),
   ("Warnzeichen", [
     "Ist das Pfeifen nach einer Sitzung lauter, fühlen sich die Ohren voll oder wund an oder wirken Alltagsgeräusche unangenehm laut, brich ab und wähle beim nächsten Mal einen niedrigeren Pegel. Anhaltende Geräuschempfindlichkeit oder Schmerz bei normalen Geräuschen gehört audiologisch abgeklärt. Maskierungsklang soll das Hören erleichtern und nie zur zusätzlichen Belastung werden."], []),
  ],
 },
 "wav-vs-streaming-tinnitus-sound": {
  "title": "WAV oder Streaming für Tinnitus-Klangtherapie: Was ist besser? | VolpSound",
  "desc": "Unkomprimiertes WAV, Apple Music, YouTube und Bluetooth im Vergleich für Klangtherapie, mit Tipps für saubere Hochton-Wiedergabe.",
  "h1": "WAV oder Streaming für Tinnitus-Klangtherapie",
  "intro": "Beides hat seinen Platz. Streaming ist bequem und ideal für den Alltag. Unkomprimierte WAV-Dateien sind besser, wenn du saubere Höhen, lückenlose Loops und Wiedergabe ohne Internetverbindung willst. Was passt, hängt davon ab, wie du hören möchtest.",
  "secs": [
   ("Was Kompression verändert", [
     "Streamingdienste liefern meist komprimiertes Audio, das etwas Detail verwirft, um Daten zu sparen. Bei normaler Musik fällt das kaum auf. Bei schmalen gefilterten Bändern oder sehr hohen Frequenzen können zusätzliche Kodierschritte Artefakte erzeugen oder Details abschwächen. WAV behält das Audio genau so, wie es gemastert wurde."], []),
   ("Loops und Lücken", [
     "Klangtherapie läuft oft stundenlang. Lokale WAV-Dateien lassen sich in den meisten Playern lückenlos wiederholen. Streaming-Apps können winzige Lücken oder Überblendungen einfügen, wenn die Gapless-Option fehlt, und kostenlose Tarife unterbrechen mit Werbung."], []),
   ("Der Bluetooth-Faktor", [
     "Bluetooth-Kopfhörer komprimieren das Audio erneut, was die Höhen beeinflussen kann. Bei Notched- oder Hochfrequenz-Inhalten liefern kabelgebundene Kopfhörer das treueste Ergebnis. Für entspanntes Hören, bei dem Präzision weniger zählt, ist Bluetooth in Ordnung."], []),
   ("So entscheidest du einfach", [], [
     "Nutze Apple Music, Spotify oder YouTube für Komfort, Entdeckung und lange Entspannungssitzungen.",
     "Nutze WAV für Offline-Hören, lückenlose Loops und präzise Hochfrequenz- oder Notched-Inhalte.",
     "Behalte beim Vergleichen dieselbe Wiedergabekette bei und die Lautstärke stets angenehm."]),
  ],
 },
})

# ───────── JA ─────────
A["ja"].update({
 "tinnitus-sleep-sound-therapy": {
  "title": "耳鳴りがあっても眠りやすく：夜に音を活用する方法 | VolpSound",
  "desc": "就寝時に耳鳴りが大きく感じる理由、小さな環境音で眠りやすくするコツ、避けたい設定ミスを解説します。",
  "h1": "耳鳴りがあっても眠りやすく：夜に音を活用する方法",
  "intro": "夜は部屋が静かで、ほかに意識を向けるものがないため、耳鳴りが大きく感じられがちです。小さくて一定の背景音を流すと、静けさが和らぎ、耳鳴りが目立ちにくくなります。効果には個人差がありますが、手軽に試せる方法のひとつです。",
  "secs": [
   ("就寝時がつらい理由", [
     "日中は交通音、会話、仕事などで脳が忙しく働いています。夜になるとそれらの音が消え、意識が耳鳴りに向かいます。眠れない不安が耳鳴りをさらに気になるものにし、眠りを妨げる悪循環になりがちです。夜の音は、この循環を断ち切ることを目的にしています。"], []),
   ("音の選び方", [
     "急な変化、声、目が覚めるような鋭いピークのない、なめらかで一定の音を選びます。ピンクノイズ、雨音、静かな扇風機の音、落ち着いたアンビエントなどが人気です。つなぎ目の聞こえない継ぎ目なしのループは重要で、再生の切り替わりが聞こえると目が覚めることがあります。数晩にわたっていくつか試してから決めましょう。"], []),
   ("設定のポイント", [], [
     "音量は小さく、耳鳴りと同じかそれより小さくします。作業ではなく背景のように感じられる程度です。",
     "一晩中イヤホンを使うと不快で、寝返りで押しつぶしやすいため、枕元のスピーカーやまくら用スピーカーがおすすめです。",
     "タイマーにするか朝まで流すかを決めます。タイマーのほうが眠れる人もいれば、完全な静寂で目覚めると耳鳴りが際立つため、連続再生を好む人もいます。",
     "1〜2週間は同じ音を使い続け、就寝前の習慣として脳に慣れさせます。"]),
   ("役立つ習慣", [
     "規則正しい睡眠時間、暗くて涼しい部屋、ゆっくりした呼吸などの短いクールダウンが助けになります。夕方以降のカフェインを控えるのも試す価値があります。睡眠不足や耳鳴りによるつらさが続く場合は、医師や聴覚の専門家に相談してください。カウンセリングを取り入れた療法などの選択肢があります。"], []),
  ],
 },
 "tinnitus-masking-volume-guide": {
  "title": "耳鳴りのマスキング音は何dBまで？安全な音量の目安 | VolpSound",
  "desc": "ミキシングポイントとは何か、なぜマスキング音を耳鳴りより大きくしないのか、音響療法を快適で安全に続けるための確認方法を紹介します。",
  "h1": "耳鳴りのマスキング音はどのくらいの音量が適切か",
  "intro": "マスキング音でいちばん多い失敗は、音量を上げすぎることです。適切なレベルは、耳鳴りを完全に消さずに混ざり合い、不快に感じない音量です。その見つけ方と、耳を守る方法をまとめます。",
  "secs": [
   ("ミキシングポイント", [
     "音響療法では「ミキシングポイント」がよく語られます。外から流す音と耳鳴りがちょうど混ざり合い、音の中にかすかに耳鳴りが聞こえる程度のレベルです。このレベルかそれより少し下にとどめると、大きなノイズで耳鳴りと戦うのではなく、脳が耳鳴りを背景の信号として扱いやすくなります。"], []),
   ("部分マスキングと完全マスキング", [
     "完全マスキングは耳鳴りを完全に覆い、すぐに楽になることがありますが、音量が大きくなり、音に頼りがちになることがあります。部分マスキングは耳鳴りをかすかに聞こえる状態に保ち、比較的穏やかです。まず部分マスキングから始め、体感に合わせて調整する方が多くいます。"], []),
   ("自分のレベルの見つけ方", [], [
     "音量をゼロから始め、音が耳鳴りと混ざり始めるまでゆっくり上げます。",
     "そこで止めます。迷ったら少し下げて、1分待ちます。",
     "毎回同じ機器とヘッドホンを使い、レベルを比較しやすくします。",
     "近くの人にヘッドホンの音がはっきり聞こえるなら、音量が大きすぎます。",
     "休憩をはさみ、大音量での長時間よりも適度な長さのセッションにします。"]),
   ("注意のサイン", [
     "聴いたあとに耳鳴りが大きくなる、耳が詰まったり痛んだりする、日常の音が不快なほど大きく感じる場合は中止し、次回はレベルを下げてください。普通の音に敏感な状態や痛みが続く場合は、聴力の検査を受けましょう。マスキング音は聴くことを楽にするものであり、新たな負担になってはいけません。"], []),
  ],
 },
 "wav-vs-streaming-tinnitus-sound": {
  "title": "耳鳴り対策の音源はWAVかストリーミングか | VolpSound",
  "desc": "非圧縮WAV、Apple Music、YouTube、Bluetoothを耳鳴りの音響療法の観点から比較し、高音域をきれいに再生するコツを紹介します。",
  "h1": "耳鳴り対策の音源はWAVかストリーミングか",
  "intro": "どちらにも使いどころがあります。ストリーミングは手軽で、毎日のリスニングに最適です。非圧縮WAVは、クリアな高音域、途切れないループ、ネット接続に左右されない再生が欲しいときに向いています。聴き方に合わせて選びましょう。",
  "secs": [
   ("圧縮で何が変わるか", [
     "ストリーミングサービスは通常、データ量を減らすため一部の情報を削った圧縮音声を配信します。普通の音楽ではほとんど気づきません。ただし、狭くフィルターをかけた帯域や非常に高い周波数では、エンコードの工程が増えることでノイズが加わったり、細部が弱まったりすることがあります。WAVはマスタリングされたままの音を保ちます。"], []),
   ("ループと途切れ", [
     "音響療法は何時間も流すことが多いものです。ローカルのWAVファイルは、多くのプレーヤーで途切れなくループ再生できます。ストリーミングアプリは、ギャップレス再生の設定がオフだと短い無音やクロスフェードが入ることがあり、無料プランでは広告で中断されることもあります。"], []),
   ("Bluetoothの影響", [
     "Bluetoothヘッドホンは音声を再度圧縮するため、高音域に影響することがあります。ノッチ加工や高周波の音源では、有線のヘッドホンがもっとも忠実に再生できます。精度があまり重要でないリラックス用途なら、Bluetoothでも問題ありません。"], []),
   ("選び方の目安", [], [
     "手軽さ、新しい音との出会い、長時間のリラックスにはApple Music、Spotify、YouTubeを使います。",
     "オフライン再生、途切れないループ、精密な高周波やノッチ加工の音源にはWAVを使います。",
     "音を比べるときは再生環境を同じにし、音量は常に快適な範囲に保ちます。"]),
  ],
 },
})


# ═════════════ Idiomas adicionales (lang_XX.py) ═════════════
import glob as _glob, os as _os
_here = _os.path.dirname(_os.path.abspath(__file__))
_ORDER = ["fr", "it", "pt", "ko", "ar", "tr", "ru", "nl", "el", "hi", "zh", "sv"]
for _code in _ORDER:
    _f = _os.path.join(_here, f"lang_{_code}.py")
    if not _os.path.exists(_f):
        continue
    _ns = {}
    with open(_f, encoding="utf-8") as _fh:
        exec(_fh.read(), _ns)
    _ui = next(v for k, v in _ns.items() if k.lower() == f"ui_{_code}")
    _a = next(v for k, v in _ns.items() if k.lower() == f"a_{_code}")
    UI[_code] = _ui
    A[_code] = _a
    GUIDE_LANGS.append(_code)
