# HOM-45 AI-werknemers volgen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een bord met elke sessie als kaart: wat hij nu doet, zijn stappen, wat hij vraagt en de volgende stap, in de kolommen Wacht op jou, Aan het werk en Klaar vandaag. Onderaan de achtergrondtaken van vandaag die een model gebruikten.
- **Stand in v1:** aan (`portaal/portaal.js:1759-1852`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft (`portaal/portaal.js:2801`).
- **Schermen:** `/#werknemers`.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/werknemers` (`portaal/portaal.js:1833`).
- **Regels:** Het scherm vraagt elke 5000 ms opnieuw zolang de hash `#werknemers` is (`portaal/portaal.js:1828`, `portaal/portaal.js:1850`). Een verborgen tabblad vraagt niets op (`portaal/portaal.js:1831`). Na een fout wacht het langer, oplopend tot 60000 ms (`portaal/portaal.js:1833`). Het werkgebied wordt afgeleid uit de naam van de map (`portaal/portaal.js:1774-1780`). Een knop bij de volgende stap kopieert de tekst naar het klembord (`portaal/portaal.js:1796-1797`, `portaal/portaal.js:1815`). Opengeklapte kaarten blijven open na verversen (`portaal/portaal.js:1837`, `portaal/portaal.js:1849`).
- **Gegevens:** Leest via de module Werknemers; schrijft niets.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werknemersScherm`, `kaart`, `gebied`, `nuDoet` | `portaal/portaal.js:1764`, `portaal/portaal.js:1798`, `portaal/portaal.js:1774`, `portaal/portaal.js:1784` |
