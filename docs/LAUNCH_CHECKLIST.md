# Launch checklist / Lista de lanzamiento

Copy this list into the first issue (or a PR description) of every new app and tick it off. / Copia esta lista en el primer issue de cada app nueva.

## Coordination / Coordinación

- **EN:** Do not edit a repo that another build task is still working on. Run this checklist **after** the app has been published by its build task.
- **ES:** No edites un repo en el que otra tarea de construcción siga trabajando. Ejecuta esta lista **después** de que esa tarea publique la app.

## Checklist (EN / ES)

- [ ] Repo created from this template (Use this template). / Repo creado desde esta plantilla.
- [ ] Repo description set, 350 characters or fewer. / Descripción del repo (máx. 350 caracteres).
- [ ] Homepage URL set (release page or site). / URL de homepage definida.
- [ ] Topics set (5-10): app-specific ones plus `open-source`, `dark-ui`, `windows`, `linux`, `gui` (only those that are true). / Topics (5-10) específicos más `open-source`, `dark-ui`, `windows`, `linux`, `gui` (solo los verdaderos).
- [ ] All placeholders replaced: `python scripts/check_template_filled.py` exits 0. / Todos los marcadores reemplazados; el script termina con código 0.
- [ ] Banner and logo customized (`assets/banner.svg`, `assets/logo.svg`) and checked in a browser for overflow. / Banner y logo personalizados y revisados.
- [ ] Screenshots are REAL, or clearly labelled "illustrative mockup, not a real screenshot / mockup ilustrativo, no captura real". / Capturas reales o mockups etiquetados.
- [ ] Download section points to a real release (`releases/latest` resolves). / La sección Descargar apunta a un release real.
- [ ] Release `v0.x` created with notes (+ binaries and sha256 values if built). / Release `v0.x` con notas (+ binarios y sha256 si se compilaron).
- [ ] Social preview uploaded **manually**: Settings > General > Social preview (the API cannot do it; convert `assets/social-preview.svg` to PNG/JPG first and check it). / Vista previa social subida a mano.
- [ ] `LICENSE`, `SECURITY.md` and `CONTRIBUTING.md` present and filled in. / Archivos de licencia, seguridad y contribución completos.
- [ ] Tests run, and the README states honestly what was and was not tested. / Pruebas ejecutadas y resultados declarados con honestidad.
- [ ] Support section: copy only the links marked operational in `docs/SUPPORT_LINKS.md` (never links marked NOT yet operational; delete the badge buttons of services not operational), each opened and working. / Sección de apoyo: copia solo los enlaces operational de `docs/SUPPORT_LINKS.md` (borra los botones de servicios no operativos).
- [ ] Create `.github/FUNDING.yml` from `docs/FUNDING.yml.example`, with only the operational links (the code-task sandbox may block `.github/`; if so, it is added by the owner/Polsia via another route, e.g. GitHub web UI or a connected-app step). / Crear `.github/FUNDING.yml` desde el ejemplo con solo los enlaces operativos (si el sandbox bloquea `.github/`, lo añade el dueño/Polsia por otra vía).
- [ ] Card added to the profile repo `lordciber12/lordciber12`: copy `assets/profile-card.svg` to its `assets/cards/` and add it to the README gallery. / Tarjeta añadida al repo de perfil.
- [ ] No unverified claims anywhere (features, platforms, performance, security). / Sin afirmaciones no verificadas.
- [ ] App included in the 9:00 report. / App incluida en el reporte de las 9:00.
