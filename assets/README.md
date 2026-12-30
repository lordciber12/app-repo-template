# assets/

Hand-written SVG artwork for a new app. Dark theme, system fonts, no external resources (no web fonts, no remote images, no scripts).
Arte SVG escrito a mano para una app nueva. Tema oscuro, fuentes del sistema, sin recursos externos.

| File | Size | Use / Uso |
|---|---|---|
| `banner.svg` | 1200x300 | Top of the README / Cabecera del README |
| `logo.svg` | 256x256 | README logo, app icon source / Logo y origen del icono |
| `social-preview.svg` | 1280x640 | GitHub social preview (upload manually) / Vista previa social (subir a mano) |
| `profile-card.svg` | 560x150 | Card for the `lordciber12` profile gallery (green Download button) / Tarjeta para la galería del perfil |

## Customize / Personalizar

1. Replace the visible ALL-CAPS template text in each SVG (app name, both pitches, platforms, version) with the real values. A search-and-replace in any editor works.
   Reemplaza el texto en MAYÚSCULAS visible en cada SVG (nombre, ambos eslóganes, plataformas, versión).
2. Keep pitches short (about 40 characters or fewer for the banner and card); SVG text does not wrap, so long text can overflow its box.
   Mantén los eslóganes cortos; el texto SVG no se ajusta solo y puede salirse de su caja.
3. Accent colour: the gradient is defined once per file as `<linearGradient id="g">` with two stops (`#22d3ee` to `#8b5cf6`). Change those two `stop-color` values to re-theme the file. Keep the green `#3fb950` for the Download button.
   Color de acento: cambia los dos `stop-color` del degradado.
4. Re-open each file in a browser to check nothing overflows after editing.

Palette: background `#0d1117`, panels `#161b22`, borders `#30363d`, text `#e6edf3`, muted `#8b949e`, accent gradient `#22d3ee` to `#8b5cf6`, green `#3fb950`.

## Social preview

GitHub's API cannot set it. Upload by hand: repository **Settings > General > Social preview**. GitHub expects a raster image (PNG/JPG/GIF), so the SVG must be converted first. / La API no puede subirla; hay que hacerlo a mano y en formato PNG/JPG.

## PNG export

No PNG export script is included, and PNG export has **not** been tested in this template. If you convert (for example by opening the SVG in a browser and taking a screenshot, or with an SVG tool of your choice), check the result by eye before uploading.
En esta plantilla **no** se ha probado ninguna exportación a PNG.

## Validation / Validación

The four SVGs were checked to parse as well-formed XML (Python `xml.dom.minidom`). That is a syntax check only.
