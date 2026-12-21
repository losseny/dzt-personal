# WSC-03 Het menu: tabbalk, lade en zijbalk

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één lijst van schermen wordt drie keer getekend: als tabbalk onderin op de telefoon, als lade (een venster dat van de zijkant komt) en als zijbalk op de computer. Onderin de lade en de zijbalk staan Hulp en uitleg en, voor wie mag, Naar Command.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen; welke knoppen zichtbaar zijn, hangt af van het recht (zie Regels).
- **Schermen:** `#tabbar`, `#lade` en `.zij` in `werk/werk.html:414`, `werk/werk.html:420-421`.
- **Routes, functie of taak:** geen route; `SCHERMEN`, `ALLEEN_LADE`, `schermLink` en het vullen van de drie plekken (`werk/scherm.js:4949-4960`).
- **Regels:**
  - De lijst: Mijn werk, Projecten, Tickets, Dev, Wie doet wat, Klanten, Chat, Seizoen, Zoeken, Cijfers, Beheer (`werk/scherm.js:4949`).
  - Seizoen, Klanten, Cijfers, Beheer, Wie doet wat en Dev staan alleen in de lade en de zijbalk, niet in de tabbalk ("de tabbalk is op 375 px vol", `werk/scherm.js:4950`). De tabbalk eindigt met de knop Menu die de lade opent (`werk/scherm.js:4953-4954`).
  - Projecten, Tickets, Wie doet wat en Dev alleen met `werk.gebruiken`; Beheer alleen met `werk.beheren`; een partner ziet alleen Projecten (`werk/scherm.js:5034-5036`).
  - Het actieve scherm krijgt `aria-current="page"`; meer schermen tellen als één menuknop (de projectpagina, de documentatie en Bespreken als Projecten; het gesprek als Chat; de overdracht en Beveiliging als Wie doet wat; Gedeeld als Mijn werk) (`werk/scherm.js:4996-4997`).
  - Een tik op een link in de lade sluit de lade (`werk/scherm.js:4958`).
  - Elk scherm heeft een eigen lijnicoon uit `ICOON` (`werk/scherm.js:14-37`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SCHERMEN`, `ALLEEN_LADE`, `schermLink` | `werk/scherm.js:4949-4952` |
| Tabbalk, lade, zijbalk | `werk/scherm.js:4953-4960` |
| Zichtbaarheid per recht | `werk/scherm.js:5034-5036` |
