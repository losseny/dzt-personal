# RIT-05 Reizen per dag in Mijn uren van Command

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de week van Command staat per dag een blok Reizen: elk agendapunt met zijn antwoord, of de knoppen Online en Hoe gekomen?, plus een antwoord voor de hele dag. In het raster staan de reizen onder de week in een blok Reizen en bonnen deze week.
- **Stand in v1:** aan in de code; het scherm `#uren` van Command is doorgestuurd naar de Uren-app (`app.js:121`; zie URN-45 in de module Uren). `[gecontroleerd]`.
- **Wie:** schrijven alleen in de eigen, open week met `rit.eigen` (`app.js:816`, `app.js:826`); lezen met `rit.eigen` voor zichzelf of `rit.overzicht` (`app.js:671`).
- **Schermen:** Command `#uren`, lijst en raster (`app.js:816`, `app.js:824-830`).
- **Routes, functie of taak:** `reisBlok` (`app.js:1698-1722`); schrijft met `POST /api/ritten` (`app.js:1705`, RIT-02); leest `GET /api/ritten` (RIT-01).
- **Regels:**
  - Een dag zonder agendapunt, zonder rit en zonder uren krijgt geen blok (`app.js:1702`).
  - Agendapunten komen uit de agendasuggesties van de module Uren, alleen met een gekoppelde agenda (`app.js:1700`).
  - Alleen afspraken op een fysieke plaats of met al een rit staan in zicht; de rest staat ingeklapt onder "n zonder rit" (`app.js:1714-1718`).
  - Online schrijft meteen een rit met vervoer `geen` (`app.js:1710`).
  - Een rit die nog in de wachtrij staat, is niet aan te passen (`app.js:1709`).
  - Zonder agendapunt in zicht staat er een rij Hele dag; met agendapunten een knop Reis zonder agendapunt (`app.js:1720-1721`).
  - De samenvatting toont vervoer, km, het bedrag van de km-vergoeding (niet bij een wachtende rit), betaalwijze met bedrag en de parkeerbonnen bij een auto (`app.js:1693-1695`).
- **Gegevens:** via de routes `rit`, `declaratie`.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de code; of iemand dit scherm nog bereikt, hangt af van het doorsturen (`[onbekend]` in productie).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `reisBlok`, `ritSamenvatting`, `MET_KM`, `AUTO` | `app.js:1698`, `app.js:1693`, `app.js:1683`, `app.js:1688` |
