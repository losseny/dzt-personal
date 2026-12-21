# WNL-18 De avondstand op Vandaag

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de rust toont Vandaag in Command alleen wat echt urgent is; de rest staat achter één regel "Nog N voor morgen". Met een knop zet de eigenaar het werk weer in beeld.
- **Stand in v1:** alleen als de server `rust: true` geeft, dus met `aanwezig` = `aan` (`locatie/routes.mjs:24`, `locatie/scherm.js:26-27`).
- **Wie:** de eigenaar ([WNL-17](wnl-17-de-chip-op-vandaag.md)).
- **Schermen:** Vandaag in Command: Wat nu, de chip en de tellers (`app.js:8372-8390`, `index.html:425-432`).
- **Routes, functie of taak:** geen eigen route; `GET /api/aanwezig`. Functies `zet`, `knop`, `morgen` in `locatie/scherm.js:11-18`; de stijl in `index.html:430-432`.
- **Regels:**
  - De avondstand is het attribuut `data-rust` op `:root`, met `dicht` of `open` (`locatie/scherm.js:4`, `locatie/scherm.js:12`). Geeft de server rust, dan wordt het `dicht`, tenzij het al gezet was: een Toon werk blijft staan tot de rust voorbij is (`locatie/scherm.js:26-27`). Geen rust: het attribuut gaat weg (`locatie/scherm.js:26`).
  - Bij `dicht` verbergt de stijl in Wat nu alles behalve wat `data-echt` heeft. Ook de rij "Nog N" verdwijnt (`index.html:430`). `data-echt` krijgen zaken die urgent zijn of Priority High hebben (`app.js:8372-8376`).
  - De knop "Nog N voor morgen" telt de niet-urgente zaken en zet de stand op `open`; de focus gaat naar Verberg werk (`locatie/scherm.js:14-18`, `app.js:8390`, `index.html:431`).
  - In de chip staat de knop Toon werk of Verberg werk, die wisselt tussen `dicht` en `open` (`locatie/scherm.js:11-13`, `locatie/scherm.js:30`).
  - Met `data-rust` zijn de rode tellers niet rood en is `#koptel` verborgen (`index.html:432`).
  - Command gebruikt `data-rust` ook bij het tonen van een nieuwe zaak: in de rust of tussen 17:30 en 07:00 komt alleen een urgente zaak er als nieuw bij (`app.js:7350`, `app.js:7518`).
- **Gegevens:** geen; niets wordt op het toestel bewaard.
- **Toets:** geen toets in de repo voor het gedrag in de browser (`locatie/toets.mjs:227`).
- **Zekerheid:** `[gecontroleerd]` voor `locatie/scherm.js` en de stijl; `app.js` is alleen op de genoemde regels gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zet`, `knop`, `morgen` | `locatie/scherm.js:12`, `locatie/scherm.js:13`, `locatie/scherm.js:18` |
| De stijl van de avondstand | `index.html:430-432` |
| `echt` en `Aanwezig.morgen` in Wat nu | `app.js:8374`, `app.js:8390` |
