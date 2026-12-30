<!--
  TEMPLATE README. Replace every ALL-CAPS token (APP_NAME, APP_SLUG, ONE_LINE_PITCH_EN,
  ONE_LINE_PITCH_ES, PLATFORMS, VERSION, ACCENT_COLOR, KOFI_URL, SPONSORS_URL)
  and delete this comment. Then run:  python scripts/check_template_filled.py
  Support buttons: the PayPal URL is already real. KOFI_URL and SPONSORS_URL stay as placeholders
  until docs/SUPPORT_LINKS.md says that service is operational; then replace them. A button whose
  service is NOT operational must be deleted from the app repo (never ship a dead link).
  Steps per new app: docs/LAUNCH_CHECKLIST.md
-->
<div align="center">

<img src="assets/banner.svg" alt="APP_NAME banner" width="100%">

<img src="assets/logo.svg" alt="APP_NAME logo" width="128" height="128">

# APP_NAME

**ONE_LINE_PITCH_EN**
<br>
*ONE_LINE_PITCH_ES*

[![License: MIT](https://img.shields.io/badge/license-MIT-3fb950?style=flat-square)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-PLATFORMS-8b5cf6?style=flat-square)](#download--descargar)
[![Release](https://img.shields.io/github/v/release/lordciber12/APP_SLUG?style=flat-square&color=22d3ee)](https://github.com/lordciber12/APP_SLUG/releases/latest)
[![Free](https://img.shields.io/badge/price-free-3fb950?style=flat-square)](#download--descargar)

**[English](#english) · [Español](#español)** · [⬇ Download / Descargar](#download--descargar) · [💖 Support / Apoya](#support-the-project--apoya-el-proyecto)

</div>

> **Status / Estado:** `ALPHA | BETA` (pick one / elige uno). EN: Early version; expect rough edges and breaking changes, and read "Honest limitations" below. ES: Versión temprana; espera detalles sin pulir y cambios incompatibles, y lee "Limitaciones honestas" más abajo.

---

## Download / Descargar

<div align="center">

### ⬇ [**Download the latest release / Descargar la última versión**](https://github.com/lordciber12/APP_SLUG/releases/latest)

</div>

| OS / Sistema | File / Archivo | sha256 |
|---|---|---|
| Windows | `APP_SLUG-VERSION-windows-x64.zip` | `SHA256_OF_FILE` |
| Linux | `APP_SLUG-VERSION-linux-x64.tar.gz` | `SHA256_OF_FILE` |
| macOS | `APP_SLUG-VERSION-macos.zip` | `SHA256_OF_FILE` |

Delete the rows for platforms you do not build. / Borra las filas de las plataformas que no compilas.

**One-step install / Instalación en un paso:**

```text
INSTALL_COMMAND_OR_ONE_SENTENCE   # e.g. unzip and run / p. ej. descomprimir y ejecutar
```

Verify the download / Verifica la descarga: `sha256sum FILE` (Linux/macOS) · `certutil -hashfile FILE SHA256` (Windows).

---

## English

### Visual tour

> **Rule:** only real screenshots/GIFs that were actually captured from the app may be shown as screenshots. Anything else must be labelled **"illustrative mockup, not a real screenshot"**.

| Screen | Image |
|---|---|
| Main window | `docs/images/main.png` (real capture, or labelled mockup) |
| Key feature | `docs/images/feature.gif` (real capture, or labelled mockup) |

<!-- When a real image exists, add it, e.g.: <img src="docs/images/main.png" alt="Main window" width="80%"> -->

No screenshots have been added yet. / Aún no se han añadido capturas.

### Features

- ✨ FEATURE_ONE: what it does for you.
- ⚡ FEATURE_TWO: why it is fast / simple.
- 🔒 FEATURE_THREE: what it keeps safe or private.
- 🎨 FEATURE_FOUR (optional): dark UI, themes, etc.

### How it works / Safety model

Describe in 3-6 sentences what the app does, what it reads/writes, whether it touches the network, and what permissions it needs. Only state what is true and verified.

### Usage

```text
APP_SLUG --help
```

Add the 2-3 most common tasks with real commands or clicks.

### FAQ

**Is it free?** Yes, MIT licensed; donations are optional.
**Which platforms are supported?** PLATFORMS. Only what is listed in "Honest limitations" as tested has been tested.
**I found a bug.** Please open an issue with steps to reproduce.

### Honest limitations

List what was **NOT** tested (OS versions, hardware, large inputs, accessibility, security review…). Example: "Tested only on one machine with OS_VERSION; not tested on X." If nothing was tested beyond running it once, say so.

### Support the project / Apoya el proyecto

If this app helped you, you can support its development. Totally optional.

<!-- KOFI_URL and SPONSORS_URL stay as placeholders until docs/SUPPORT_LINKS.md marks them operational. -->
<p align="center">
  <a href="https://www.paypal.com/donate/?business=selementx12%40gmail.com&no_recurring=0&currency_code=USD"><img alt="Donate with PayPal" src="https://img.shields.io/badge/Donate-PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white"></a>
  <a href="KOFI_URL"><img alt="Support on Ko-fi" src="https://img.shields.io/badge/Support-Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white"></a>
  <a href="SPONSORS_URL"><img alt="Sponsor on GitHub" src="https://img.shields.io/badge/Sponsor-GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white"></a>
</p>

No amount is required and nothing is promised in return. The app stays free either way. Thank you!

### Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: [SECURITY.md](SECURITY.md). Changes: [CHANGELOG.md](CHANGELOG.md).

---

## Español

### Recorrido visual

> **Regla:** solo se muestran como capturas las capturas/GIFs reales tomados de la app. Todo lo demás debe etiquetarse **"mockup ilustrativo, no captura real"**.

| Pantalla | Imagen |
|---|---|
| Ventana principal | `docs/images/main.png` (captura real, o mockup etiquetado) |
| Función clave | `docs/images/feature.gif` (captura real, o mockup etiquetado) |

<!-- Cuando exista una imagen real, añádela, p. ej.: <img src="docs/images/main.png" alt="Ventana principal" width="80%"> -->

### Características

- ✨ FEATURE_ONE: qué hace por ti.
- ⚡ FEATURE_TWO: por qué es rápida / simple.
- 🔒 FEATURE_THREE: qué protege o mantiene privado.
- 🎨 FEATURE_FOUR (opcional): interfaz oscura, temas, etc.

### Cómo funciona / Modelo de seguridad

Describe en 3-6 frases qué hace la app, qué lee/escribe, si usa la red y qué permisos necesita. Declara solo lo que es verdad y está verificado.

### Uso

```text
APP_SLUG --help
```

Añade las 2-3 tareas más comunes con comandos o clics reales.

### Preguntas frecuentes

**¿Es gratis?** Sí, licencia MIT; las donaciones son opcionales.
**¿Qué plataformas soporta?** PLATFORMS. Solo lo marcado como probado en "Limitaciones honestas" se ha probado.
**Encontré un error.** Abre un issue con los pasos para reproducirlo.

### Limitaciones honestas

Lista lo que **NO** se probó (versiones de SO, hardware, entradas grandes, accesibilidad, revisión de seguridad…). Ejemplo: "Probada solo en un equipo con OS_VERSION; no probada en X." Si no se probó más que ejecutarla una vez, dilo.

### Apoya el proyecto

Si esta app te sirvió, puedes apoyar su desarrollo. Totalmente opcional.

<!-- KOFI_URL and SPONSORS_URL stay as placeholders until docs/SUPPORT_LINKS.md marks them operational. -->
<p align="center">
  <a href="https://www.paypal.com/donate/?business=selementx12%40gmail.com&no_recurring=0&currency_code=USD"><img alt="Donar con PayPal" src="https://img.shields.io/badge/Donate-PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white"></a>
  <a href="KOFI_URL"><img alt="Apoyar en Ko-fi" src="https://img.shields.io/badge/Support-Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white"></a>
  <a href="SPONSORS_URL"><img alt="Patrocinar en GitHub" src="https://img.shields.io/badge/Sponsor-GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white"></a>
</p>

No se requiere ningún monto y no se promete nada a cambio. La app sigue siendo gratis de todos modos. ¡Gracias!

### Contribuir

Se aceptan issues y pull requests. Ver [CONTRIBUTING.md](CONTRIBUTING.md). Reportes de seguridad: [SECURITY.md](SECURITY.md). Cambios: [CHANGELOG.md](CHANGELOG.md).

---

<div align="center">

© YEAR Anthony Atencio / Elementx Corporation · MIT License

EN: Independent project; not affiliated with, endorsed by or sponsored by any third-party company or product mentioned.
<br>
ES: Proyecto independiente; sin afiliación, respaldo ni patrocinio de ninguna empresa o producto de terceros mencionado.

</div>
