# PRJ-12 Het zicht van een rapport zetten en een gedeelde PDF weghalen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een rapport van het project kiezen wie het ziet (Openbaar: ook de klant in Mijn DZT; Intern: het team; Vertrouwelijk: de eigenaar en de projectleider) en een gedeelde PDF weer weghalen.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:230`).
- **Wie:** zicht: de eigenaar of de leider van het lopende project (`werk/projecten.mjs:551`). Weghalen: dezelfde en de leider alleen wat hij zelf deelde; de eigenaar alles (`werk/projecten.mjs:562`).
- **Schermen:** Werk, projectpagina, blok Reports: per rapport een keuzelijst zicht en een knop Weghalen voor wat je zelf deelde (`reportsBlok`, `werk/scherm.js:3633-3652`; `zichtKeuze`, `werk/scherm.js:3623-3631`). Versies van hetzelfde rapport staan op één regel (`werk/scherm.js:3634-3645`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/klantdocumentzicht` (`werk/projecten.mjs:550-558`); `POST /api/werkprojecten/:id/klantdocumentweg` (`werk/projecten.mjs:559-566`).
- **Regels:** het document moet bij dit project horen, anders 404 (`werk/projecten.mjs:554-555`, `werk/projecten.mjs:562-563`). Weghalen verwijdert de rij (`DELETE`, `werk/projecten.mjs:562`). Audit `document.zicht` en `document.verwijderd` (`werk/projecten.mjs:556`, `werk/projecten.mjs:564`).
- **Gegevens:** schrijft `klant_document`, `audit_event`.
- **Toets:** `klantportaal/toets.mjs:509`, `klantportaal/toets.mjs:523-524`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/klantdocumentzicht'`, `'…/klantdocumentweg'` | `werk/projecten.mjs:550`, `werk/projecten.mjs:559` |
| `zichtKeuze`, `ZICHT` | `werk/scherm.js:3624`, `werk/scherm.js:3623` |
