# VolpSoundM

Sitio oficial multilingüe de **VolpSound** desplegado en GitHub Pages (`https://volpcsinfo.github.io/VolpSoundM/`) con **HTML, CSS y JS puros (sin npm ni build step en producción)**.

## Idiomas indexados (16 idiomas)
- Inglés (`/` - `x-default`)
- Español (`/es/` — prioriza App Android `$2.99 USD/mes`, Guía Kindle y YouTube ES)
- Alemán (`/de/`), Francés (`/fr/`), Italiano (`/it/`), Portugués (`/pt/`)
- Japonés (`/ja/`), Coreano (`/ko/`), Árabe (`/ar/` con soporte RTL)
- Turco (`/tr/`), Ruso (`/ru/`), Neerlandés (`/nl/`), Griego (`/el/`), Hindi (`/hi/`), Chino Simplificado (`/zh/`), Sueco (`/sv/`)

## Estructura estática (lista para GitHub Pages)
- `style.css` — Sistema de diseño puro CSS responsivo (móvil, tablet y escritorio), tema oscuro/claro (`data-theme`), tipografía `Manrope` + `DM Sans` + `JetBrains Mono` y soporte RTL.
- `links.js` — JS vanilla sin dependencias: selector de idioma (conserva UTM y hash), cambio de tema, menú móvil, filtros de Gumroad, Buscador Interactivo de 17 bandas con vista previa de tono a volumen bajo (Web Audio API), barra inteligente al hacer scroll y hook opcional para GoatCounter (`window.goatcounter.count`).
- `manifest.webmanifest` — Manifiesto web estático.
- `assets/` — Imágenes optimizadas (`volpsound-logo.jpg`, `favicon-192.png`, `apple-touch-icon.png`, `og-banner.jpg`, `studio-wav.jpg`, `sleep-night.jpg`).
- `sitemap.xml` — 320 URLs (16 portadas + 16 índices `/guides/` + 288 artículos) con `<lastmod>` y `hreflang`.
- `robots.txt`, `.nojekyll`, `llms.txt`, `404.html` — Optimizados para rastreo e indexación en Google Search y GitHub Pages.

## Regenerar páginas HTML
Las páginas generadas ya están listas para subir directamente a GitHub Pages. Si editas textos, enlaces o precios en Python:
```bash
python3 build_seo.py
```
Archivos de datos:
- `catalog_data.py` — Estadísticas públicas seguras para clientes (sin ingresos internos, regalías, RPM ni CTR), 17 singles/EPs de frecuencia pura, 28 pistas exactas Color+Hz (sin los 4 álbumes completos de colores) y enlaces oficiales YouTube EN/ES.
- `products_data.py` — 8 productos publicados en Gumroad (`PRODUCTS`, `DESC`, `PRODUCT_SLUG`).
- `i18n_ui.py` — Textos de interfaz no médicos en los 16 idiomas.
- `guides_content.py`, `lang_*.py`, `guides_bridge_meta.py` y `guides_bridge_part1..4.py` — 18 guías SEO × 16 idiomas (288 artículos + 16 páginas índice `/guides/`).

## Analítica opcional (sin cookies)
Para activar estadísticas de clics en `links.js`, añade el script de GoatCounter en `build_seo.py` y vuelve a ejecutar `python3 build_seo.py`.

