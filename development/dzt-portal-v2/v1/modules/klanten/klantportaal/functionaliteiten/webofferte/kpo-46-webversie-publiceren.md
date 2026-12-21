# KPO-46 Een webversie publiceren bij het concept van een offerte

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een zip met de webpagina van een offerte (index.html, bestanden en `netlify/functions/version.json`) wordt de webversie van de versie die nu concept is. De status blijft concept; pas na uitgifte ziet de klant hem.
- **Stand in v1:** aan; geen flag in de route (`webofferte/webofferte.mjs:253-256`).
- **Wie:** `offerte.schrijven` of `cc.eigenaar`; de eigenaar bij elk concept, een ander alleen bij zijn eigen concept dat hij via Claude opstelde (`webofferte/webofferte.mjs:186-190`, `webofferte/webofferte.mjs:181-182`).
- **Schermen:** geen scherm in deze module; de MCP-tool `offerte_webversie` (`mcp-tools.mjs:394`).
- **Routes, functie of taak:** `POST /api/offertes/:id/web` met de zip als base64 (`webofferte/webofferte.mjs:253-256`); `publiceer`, `leesZip`, `keurBundel` (`webofferte/webofferte.mjs:203-224`, `:48-83`, `:86-111`).
- **Regels:** zip hooguit 25 MB, uitgepakt hooguit 80 MB, hooguit 300 bestanden, geen zip64 (`webofferte/webofferte.mjs:27`, `webofferte/webofferte.mjs:54-56`, `webofferte/webofferte.mjs:205`). Alleen opslaan en deflate; bestandsnamen zonder `..` of `//` (`webofferte/webofferte.mjs:67`, `webofferte/webofferte.mjs:76-78`). Een map vooraan valt weg; `index.html` en `version.json` verplicht; `version.json` met `ref`, `hash` (sha256), `binding`, `valid_until`, `base` en `options` (hooguit 100) (`webofferte/webofferte.mjs:86-111`). Alleen bij status `concept`, anders 409 (`webofferte/webofferte.mjs:208`). `ref` moet gelijk zijn aan het offertenummer, hoofdletters maken niet uit (`webofferte/webofferte.mjs:210`). Dezelfde hash als de lopende bundel geeft die terug zonder nieuwe rij (`webofferte/webofferte.mjs:211-212`). Een vorige bundel krijgt `vervangen` en blijft bewaard (`webofferte/webofferte.mjs:215`). `valid_until` uit de bundel zet `offerte.geldig_tot`; zonder blijft die van de offerte staan (`webofferte/webofferte.mjs:213-214`, `webofferte/webofferte.mjs:220`). Na uitgifte ligt de bundel vast door een trigger (`migraties/1232-webofferte.sql:75-99`). Audit `offerte.webversie` (`webofferte/webofferte.mjs:221`).
- **Gegevens:** schrijft `offerte_web`, `offerte_web_bestand`, `offerte` (`geldig_tot`), `audit_event`.
- **Toets:** `webofferte/toets.mjs:75`, `webofferte/toets.mjs:96`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/web'`, `publiceer`, `magWeb` | `webofferte/webofferte.mjs:253`, `:203`, `:187` |
| `leesZip`, `keurBundel`, `EIGEN_CONCEPT` | `webofferte/webofferte.mjs:48`, `:86`, `:181` |
