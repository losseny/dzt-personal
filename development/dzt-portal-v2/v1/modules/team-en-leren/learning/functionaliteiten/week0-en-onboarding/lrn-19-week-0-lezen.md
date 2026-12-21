# LRN-19 Week 0 lezen met een checkvraag

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Week 0 (welkom bij DZT) is vaste tekst in vijf onderdelen, elk met een plaatje en één meerkeuzevraag. Gelezen telt met het gekozen antwoord; een fout antwoord kan opnieuw.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** wie een profiel heeft (`learning/routes.mjs:472`); begeleider en eigenaar zien de stand (RLS `lezen`, `migraties/961-learning.sql:150-154`).
- **Schermen:** `#week0/<id>` (`learning.js:522-541`); de kaart Week 0 op het startscherm (`learning.js:284-287`).
- **Routes, functie of taak:** `POST /api/learning` met `week0` (`learning/routes.mjs:471-479`); `WEEK0` (`learning/welkom.mjs:13-69`).
- **Regels:**
  - De keuze moet een geldige optie zijn; `check_goed` wordt waar zodra één keer goed is beantwoord en blijft waar (`learning/routes.mjs:474-476`).
  - Week 0 is af als elk onderdeel goed is beantwoord en de huisregels op akkoord staan (`learning/dagplan.mjs:23`); dan vinkt de ochtendtaak van vandaag vanzelf af (`learning/routes.mjs:442`, `learning/routes.mjs:477`).
  - Er komt geen model aan te pas (`learning/welkom.mjs:6`).
  - In de tekst van het onderdeel over het team staan namen van collega's (`learning/welkom.mjs:27-31`; namen niet overgenomen).
- **Gegevens:** schrijft `learning.week0`, `learning.dagtaak`.
- **Toets:** `learning/toets.mjs:449` (Week 0 en de huisregels).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `WEEK0`, `WEEK0_IDS`, `BEELDEN` | `learning/welkom.mjs:13`, `learning/welkom.mjs:70`, `learning/welkom.mjs:71` |
| `case 'week0'`, `week0Klaar` | `learning/routes.mjs:471`, `learning/routes.mjs:442` |
| `week0Scherm` | `learning.js:522` |
