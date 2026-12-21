# ASS-11 De blokken zonder eigen scherm

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op `#scherm?blok=…` tekent Command een vaste kaart uit bestaande routes: Learning (stagiairs en losse opdrachten), Nu (de momentkaart), Project (ASS-12), Todo's (met de knoppen Klaar en Kantoor), Tips van de board, Te doen (wat nu en vandaag op Open staat) en Gesprek (de gespreksnotities van vandaag, ASS-14).
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** de eigenaar in Command; de routes die een kaart leest keuren zelf.
- **Schermen:** Command `#scherm` (`app.js:368`, `app.js:3993-3999`).
- **Routes, functie of taak:** `toonScherm` en `BLOK_TEKEN` (`app.js:3993-4077`). Gelezen: `GET /api/learningstatus` (`app.js:4007`), `GET /api/project` (`app.js:4020`), `GET /api/todo` en `POST /api/todo` (`app.js:4036`, `app.js:4041`, `app.js:4048`), `GET /api/boardtips` (`app.js:4060`), `GET /api/open` (`app.js:4065`), `GET /api/gespreknotities` (`app.js:4070`).
- **Regels:**
  - Een blok dat niet in `BLOK_TEKEN` staat geeft "Dit blok bestaat niet." (`app.js:3997-3998`); een fout bij het laden toont "Niet geladen" (`app.js:3999`).
  - Todo's: filter `vandaag` (Today, hoge prioriteit of datum vandaag of eerder), `klant` (naam bevat de klant) of `alle` (`app.js:4036-4037`). Klaar zet de todo op klaar; Kantoor zet of haalt de herinnering bij aankomst op kantoor (`app.js:4039-4052`). Zijn de todo's niet gelezen, dan een melding (`app.js:4056`).
  - Te doen: rijen met rang 0 of 1, nooit privé, hooguit 12 (`app.js:4066-4067`).
  - Project: wat niet gelezen kon worden staat als "Niet gelezen: …" onderaan (`app.js:4032`).
- **Gegevens:** via de genoemde routes; zelf geen tabel.
- **Toets:** geen toets gevonden voor `BLOK_TEKEN`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonScherm`, `BLOK_TEKEN` | `app.js:3993`, `app.js:4004` |
| De kaarten `learning`, `nu`, `project`, `todos`, `tips`, `herinneringen`, `gesprek` | `app.js:4006`, `app.js:4016`, `app.js:4019`, `app.js:4035`, `app.js:4059`, `app.js:4064`, `app.js:4069` |
