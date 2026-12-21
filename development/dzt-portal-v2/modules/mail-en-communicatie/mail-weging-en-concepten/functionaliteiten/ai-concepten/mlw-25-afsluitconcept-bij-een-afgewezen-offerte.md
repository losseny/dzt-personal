# MLW-25 Het afsluitconcept bij een afgewezen offerte

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wijst een klant een offerte af, dan schrijft het model een korte, warme afsluiting: bedanken, de deur open, geen prijs, datum of toezegging. Het wordt een concept in DZT; de uitvoerder van de mailacties (module mail-naar-werk) roept dit aan.
- **Stand in v1:** achter de beleidssleutel `afwijzing` (MLW-09, `mail/acties.mjs:168`); de functie zelf heeft geen flag. `[gecontroleerd]`.
- **Wie:** geen gebruiker; het concept komt op naam van de actor die de uitvoerder meegeeft (`mail/concepten-ai.mjs:479`).
- **Schermen:** het voorstel in de stapel; de tag met Ongedaan in het gesprek (`app.js:4203-4215`).
- **Routes, functie of taak:** `schrijfAfsluiting` (`mail/concepten-ai.mjs:479-501`), `afsluitPrompt` (`mail/concepten-ai.mjs:462-476`), `keurAfsluittekst` (`mail/concepten-ai.mjs:449-460`); aangeroepen uit `mail/notion-todo.mjs:17`.
- **Regels:** binnen het dagbudget (`mail/concepten-ai.mjs:481`); niet privé of reis (`mail/concepten-ai.mjs:487`). De keuring: hooguit `MAX_AFSLUITTEKST` (600) tekens; geen cijfer, valuta of procent; geen woord uit een vaste lijst van prijs, dagen, maanden, morgen, volgende week, beloven, garanderen of toezeggen ("goedemorgen" telt niet); geen @, <, >, link of www (`mail/concepten-ai.mjs:433-460`).
- **Gegevens:** schrijft `mail_weging_dag`, `mail_drafts`.
- **Toets:** `mail/toets.mjs:1293` (afsluitconcept bij een afgewezen offerte).
- **Zekerheid:** `[gecontroleerd]` voor deze functie; de aanroep in `mail/notion-todo.mjs` is hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schrijfAfsluiting`, `keurAfsluittekst`, `PRIJS_DATUM_TOEZEGGING` | `mail/concepten-ai.mjs:479`, `mail/concepten-ai.mjs:449`, `mail/concepten-ai.mjs:434` |
