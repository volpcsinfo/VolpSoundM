# VolpSoundM

Sitio oficial multilingüe de **VolpSound** desplegado en GitHub Pages (`https://volpcsinfo.github.io/VolpSoundM/`).

## Idiomas indexados (16 idiomas)
- Inglés (`/` - `x-default`)
- Español (`/es/`)
- Alemán (`/de/`)
- Francés (`/fr/`)
- Italiano (`/it/`)
- Portugués (`/pt/`)
- Japonés (`/ja/`)
- Coreano (`/ko/`)
- Árabe (`/ar/` - con soporte RTL)
- Turco (`/tr/`)
- Ruso (`/ru/`)
- Neerlandés / Holandés (`/nl/`)
- Griego (`/el/`)
- Hindi (`/hi/`)
- Chino Simplificado (`/zh/`)
- Sueco (`/sv/`)

## Actualizar contenido o agregar nuevos packs
Edita el diccionario `T` y `URLS` dentro de `build_seo.py` y ejecuta:
```bash
python build_seo.py
```
Esto regenera automáticamente las 16 páginas HTML con sus etiquetas `hreflang`, `canonical`, datos estructurados JSON-LD y el `sitemap.xml`.

## Guías SEO (6 artículos x 16 idiomas)
Contenido en `guides_content.py` (en, es, de, ja) y `lang_XX.py` (resto de idiomas); se generan con `python build_seo.py` en `/guides/<slug>/`, `/es/guides/<slug>/`, `/de/guides/<slug>/`, `/ja/guides/<slug>/`.
Slugs: `pink-vs-brown-noise-tinnitus`, `tinnitus-pitch-frequency-at-home`, `notched-noise-tinnitus-relief`, `tinnitus-sleep-sound-therapy`, `tinnitus-masking-volume-guide`, `wav-vs-streaming-tinnitus-sound`.
Cada guía lleva enlaces a Apple Music y Gumroad con UTM (`utm_campaign=<tema>_<idioma>`), hreflang, JSON-LD y entrada en `sitemap.xml`.

## Catálogo de productos (Gumroad)
Nombre, precio, enlace e icono de cada producto están en `products_data.py` (`PRODUCTS`), y sus descripciones en los 16 idiomas en `DESC`.
Cambia ahí un precio o nombre y ejecuta `python build_seo.py` para actualizar las 16 páginas de inicio y los botones de las guías.
