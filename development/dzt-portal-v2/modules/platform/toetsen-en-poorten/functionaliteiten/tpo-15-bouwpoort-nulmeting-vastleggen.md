# TPO-15 Bouwpoort: de nulmeting van de datums vastleggen

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met een vlag schrijft de bouwpoort de huidige telling van vaste datums als nieuwe nulmeting.
- **Stand in v1:** aan.
- **Wie:** wie het commando draait in een werkmap; de code vraagt geen bevestiging.
- **Schermen:** geen scherm; `node bouwpoort.mjs --vastleggen` (`bouwpoort.mjs:9`).
- **Routes, functie of taak:** geen route; `bouwpoort.mjs:70-75`.
- **Regels:**
  - Het veld `datums` in `bouwpoort.json` wordt vervangen door de telling van nu, per bestand het aantal, op naam gesorteerd; `terug_vanaf` blijft staan (`bouwpoort.mjs:71-72`).
  - Een bestand zonder vaste datums komt niet in de lijst (`bouwpoort.mjs:42`, `bouwpoort.mjs:71`).
  - Het script meldt het totaal en het aantal bestanden en stopt met exitcode 0, zonder de fouten van de migraties te tonen (`bouwpoort.mjs:73-74`).
  - Het commentaar vraagt de reden in de commit te zetten (`bouwpoort.mjs:9`); de code dwingt dat niet af.
- **Gegevens:** schrijft `bouwpoort.json`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tak `--vastleggen` | `bouwpoort.mjs:70-75` |
| `LIJST` | `bouwpoort.mjs:14` |
