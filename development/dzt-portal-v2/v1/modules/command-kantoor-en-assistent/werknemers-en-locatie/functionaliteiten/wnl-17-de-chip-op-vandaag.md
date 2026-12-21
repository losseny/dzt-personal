# WNL-17 De chip op Vandaag

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de kop van Vandaag in Command staat een chip zoals "Thuis · sinds 18:05 · rust".
- **Stand in v1:** alleen met `aanwezig` = `schaduw` of `aan`; in `schaduw` met "(proef)" erachter (`locatie/routes.mjs:21-22`, `locatie/kern.mjs:54`). Beginwaarde `uit` (`migraties/701-locatie-aanwezig.sql:5`).
- **Wie:** alleen de eigenaar (`isFitEigenaar`, `fit/routes.mjs:17`), nooit een lokale identiteit (`locatie/routes.mjs:21`). Het scherm vraagt het alleen op als `isEigenaar()` waar is (`locatie/scherm.js:25`); die functie vergelijkt met een vast e-mailadres (`app.js:3124`, adres niet overgenomen).
- **Schermen:** de kop van Vandaag in Command (`app.js:7869-7870`). Het script is `/locatie-scherm.js` (`server.mjs:1197`), geladen na `app.js` (`index.html:1884`) en in `VOORAF` van de servicewerker (`sw.js:12`). Stijl: `index.html:428-429`.
- **Routes, functie of taak:** `GET /api/aanwezig` (`locatie/routes.mjs:20-25`); `chip` (`locatie/kern.mjs:49-55`); `Aanwezig.kop` en `lees` (`locatie/scherm.js:21-33`).
- **Regels:**
  - Niet de eigenaar, een lokale identiteit of `aanwezig` = `uit`: 404 (`locatie/routes.mjs:21-22`).
  - Het antwoord is `{ tekst, rust }`; `rust` is alleen waar met `aanwezig` = `aan` (`locatie/routes.mjs:24`).
  - De tekst: "Thuis", "Op kantoor" of "Weg", dan " · sinds " met niets (vandaag), "gisteren " of de datum als dag-maand, gevolgd door de tijd in Amsterdam; daarna " · rust" waar rust geldt en " (proef)" in de schaduw. Zonder stand geen tekst (`locatie/kern.mjs:49-55`).
  - Op het scherm: bij 404, offline of zonder stand geen chip; een andere fout alleen met de status in de console (`locatie/scherm.js:24-25`, `locatie/scherm.js:29-30`).
  - De chip wordt alleen bij de eerste tekening van de kop gebouwd (`locatie/scherm.js:32-33`); stond Vandaag er al voordat het script laadde, dan komt de chip er alsnog in (`locatie/scherm.js:37-39`).
  - Terug in de app: opnieuw lezen, hooguit eens per 30 seconden (`locatie/scherm.js:35-36`).
  - `/api/aanwezig` staat in `NIET_LOKAAL`: niet in de kopie op het toestel (`locatie/scherm.js:6`, `app.js:5088`).
  - De route schrijft niets (`locatie/routes.mjs:7`).
- **Gegevens:** leest `locatie_beleid`, `locatie_aanwezig`.
- **Toets:** `locatie/toets.mjs:54-63` (chip), `locatie/toets.mjs:201-226` (de route), `locatie/toets.mjs:227-233` (het script geserveerd en aangesloten). Het gedrag in de browser is volgens de toets daar getoetst, niet in de repo (`locatie/toets.mjs:227`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/aanwezig` | `locatie/routes.mjs:20` |
| `chip` | `locatie/kern.mjs:49` |
| `Aanwezig`, `lees`, `kop` | `locatie/scherm.js:8`, `locatie/scherm.js:21`, `locatie/scherm.js:33` |
| De plek in de kop | `app.js:7870` |
