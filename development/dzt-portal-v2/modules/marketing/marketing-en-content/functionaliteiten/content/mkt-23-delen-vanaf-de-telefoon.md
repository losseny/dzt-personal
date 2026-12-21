# MKT-23 Delen vanaf de telefoon

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een video vanuit de galerij van de telefoon delen met DZT Content; de pagina uploadt hem daarna in delen.
- **Stand in v1:** achter de flag `content` (true) (MKT-20); werkt als de pagina als app op het beginscherm staat (`content/content.webmanifest`). `[gecontroleerd]`.
- **Wie:** de eigenaar.
- **Schermen:** Delen in het besturingssysteem naar DZT Content; daarna `/content#gedeeld` (`content/scherm.js:298`).
- **Routes, functie of taak:** `share_target` met `POST /content/deel` en het veld `video` (`content/content.webmanifest:15-20`); de servicewerker van Command vangt dat af (`sw.js:29-38`); `gedeeld` (`content/scherm.js:128-135`).
- **Regels:** de servicewerker zet het bestand in de cache `dzt-gedeeld` onder `/content/gedeeld` met de naam in de kop `x-naam` en stuurt door naar `/content#gedeeld` met 303 (`sw.js:31-37`); het bestand gaat dus niet als één verzoek door de tunnel (`sw.js:29-30`). De pagina haalt het uit de cache, haalt het uit de cache weg en start de upload (MKT-22) (`content/scherm.js:129-134`). De pagina registreert `/sw.js` (`content/scherm.js:302`) en linkt het manifest (`content/content.html:4`).
- **Gegevens:** de cache in de browser; daarna als MKT-22.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; of het op elk toestel werkt is niet onderzocht `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `share_target` | `content/content.webmanifest:15` |
| De tak `/content/deel` in de servicewerker | `sw.js:31` |
| `gedeeld` | `content/scherm.js:128` |
