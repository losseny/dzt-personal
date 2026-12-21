# HOM-69 Kies je dashboard: vijftien vormen van hetzelfde bord bekijken

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een pagina met vijftien vormen van hetzelfde takenbord, voor twee rollen (IT'er en developer), gevuld met vaste voorbeelden. Een tik op een briefje streept het door, alleen op dit scherm.
- **Stand in v1:** de pagina bestaat op `/kies` (`server.mjs:1224`). De regel in het menu staat achter `//` in een commentaar en is dus geen code (`dzt-schil.js:684`); een andere link naar `/kies` is in de `.js`-, `.mjs`- en `.html`-bestanden niet gevonden. `[gecontroleerd]`.
- **Wie:** Wie de pagina opent en voor wie `GET /api/dashboardkeuze` lukt: niet het agent-account en niet de rollen partner, marketing, klant en finance (`kantoor/dashboardkeuze.mjs:14`, `kantoor/dashboardkeuze.mjs:35`). Anders staat er de foutmelding van de route (`kies/scherm.js:134-140`).
- **Schermen:** `/kies` (`kies/kies.html`, `kies/scherm.js`); op het portaaladres toegelaten in `PORTAAL_SCHIL` (`server.mjs:268`).
- **Routes, functie of taak:** Statische paden `/kies` en `/kies.js` (`server.mjs:1224`). Leest `GET /api/dashboardkeuze` (`kies/scherm.js:136`).
- **Regels:** De voorbeelden staan hard in het script; daarin staan namen van klanten en van medewerkers (`kies/scherm.js:9-34`, namen niet overgenomen). De namen en de uitleg van de vijftien borden staan in `NAMEN` en `UITLEG` (`kies/scherm.js:35-41`). Elk bord heeft een eigen tekenfunctie in `BORD` (`kies/scherm.js:52-83`). Doorstrepen staat alleen in het geheugen van de pagina (`kies/scherm.js:44`, `kies/scherm.js:131`). De tabs wisselen tussen de twee rollen (`kies/scherm.js:97`, `kies/scherm.js:129`).
- **Gegevens:** Leest `dashboard_keuze` via `GET /api/dashboardkeuze` (`kantoor/dashboardkeuze.mjs:38`; zie [HOM-70](hom-70-de-keuze-opslaan-of-intrekken.md) en [HOM-71](hom-71-de-telling-voor-de-eigenaar.md)).
- **Toets:** geen toets gevonden voor `kies/`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `DATA`, `NAMEN`, `UITLEG`, `BORD` | `kies/scherm.js:9`, `kies/scherm.js:35`, `kies/scherm.js:37`, `kies/scherm.js:52` |
| `teken`, `laad` | `kies/scherm.js:93`, `kies/scherm.js:134` |
| De menuregel in commentaar | `dzt-schil.js:684` |
