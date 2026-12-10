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
