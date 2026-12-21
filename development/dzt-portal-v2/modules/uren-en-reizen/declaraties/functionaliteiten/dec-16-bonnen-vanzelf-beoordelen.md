# DEC-16 Bonnen vanzelf beoordelen tot de grens per dag

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur kijkt een regel naar privé voorgeschoten bonnen van medewerkers in een ingediende of goedgekeurde week. Per persoon per dag: blijft de som binnen de grens en heeft elke bon van die dag een bestand, dan is de bon vanzelf akkoord. Anders wacht hij op de eigenaar.
- **Stand in v1:** aan; geen schakelaar: de regel loopt ook als de bundel uit staat (`declaraties/bundel.mjs:150`). Een regel, geen AI (`declaraties/bundel.mjs:4`, `achtergrond.mjs:47`).
- **Wie:** het systeem; de taak `declaratie-bundel` (DEC-23).
- **Schermen:** geen scherm. De stand staat bij de bon (DEC-10, DEC-12) en in Bonnen: akkoord (DEC-18).
- **Routes, functie of taak:** `beoordeel` (`declaraties/bundel.mjs:56-69`).
- **Regels:**
  - Welke bonnen: `betaald = 'prive'`, geen concept, datum vanaf `VANAF` (17 november 2026), niet van de eigenaar (vergelijking op e-mailadres zonder hoofdletters) (`declaraties/bundel.mjs:24`, `declaraties/bundel.mjs:46`).
  - Niet afgewezen en de week is `ingediend` of `goedgekeurd` (`declaraties/bundel.mjs:62-63`).
  - Alleen bonnen zonder besluit krijgen een besluit (`declaraties/bundel.mjs:66`).
  - Per persoon en dag: som van de bedragen tot en met de grens en elke bon met een bestand (`declaraties/bundel.mjs:64-65`).
  - Nooit vanzelf: soort `dagvergoeding` of een bon met `bron` of `reis_id` (`declaraties/bundel.mjs:60`).
  - De grens komt uit `declaratie_bundel.grens_cent`; ongeldig of ontbrekend is 7500 cent; hooguit 100000 (`declaraties/bundel.mjs:37-39`).
  - Per besluit een logboekregel `declaratie.akkoord_auto` of `declaratie.akkoord_wacht` zonder gebruiker en zonder details (`declaraties/bundel.mjs:67`).
  - Geeft het aantal auto en wacht terug (`declaraties/bundel.mjs:68`).
- **Gegevens:** leest `declaratie`, `gebruiker`, `uur_week`, `instelling`; schrijft `declaratie.akkoord`, `akkoord_op`, `audit_event`.
- **Toets:** `declaraties/toets.mjs:65-71` (75,00 akkoord, 75,01, zonder bestand en dagvergoeding wachten, eigenaar en open week niet beoordeeld, audit zonder details).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `beoordeel`, `TELT`, `VANAF` | `declaraties/bundel.mjs:56`, `declaraties/bundel.mjs:46`, `declaraties/bundel.mjs:24` |
| `bundelInstelling` | `declaraties/bundel.mjs:35-40` |
