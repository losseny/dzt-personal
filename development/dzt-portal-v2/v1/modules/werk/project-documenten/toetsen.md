# Project-documenten: toetsen

**Module:** [Project-documenten](project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `werk/toets-projectdoc.mjs` | ja (`package.json:18`) | De documentatie: zien en wijzigen, een stagiair niet, het wachtwoord versleuteld en alleen op Toon, de import (`:18`), foto's (`:105`), het rapport (`:119`), engineering, kabels en patchpoorten (`:134-312`), de modelfoto (`:317`), storingen (`:343`), tekeningen en stippen (`:364-379`), notities en meetings (`:396-508`, horen bij Projecten), vervangen en Klant mag zien (`:527-563`), plekken (`:567-597`), Neryx (`:604-661`), meldingen zonder documentatie (`:668`), verbindingen (`:718`) |
| `documenten/toets.mjs` | ja (`package.json:18`) | Documenten: de regels (`:7`), alleen het team (`:42`), `row_version` en geen verwijderen (`:58`), de kopie (`:65`), de projectpagina (`:77`), offerte, HTML niet inline en 5xx tijdelijk (`:80`), het projectlog (`:95`, hoort bij Projecten), 1191 heen en terug (`:102`) |
| `docmap/toets.mjs` | ja (`package.json:18`) | De documentatiemap: namen (`:9`), een nep-Drive (`:14`), de ronde uit, aan, nog eens, half gelukt, fout en schaduw (`:72-110`), de knop en de rechten (`:118`), nooit delen of verwijderen (`:136`) |
| `werk/toets-partner.mjs` | ja | Welke paden van de documentatie de partner open en dicht heeft (`:14-19`) |
| `werk/toets-offline.mjs` | ja | De wachtrij voor een regel en een foto (`:14-19`) |
| `werk/toets-klantoverzicht.mjs` | ja | `rustdeskLink` (`:23-24`) |
| `urenmcp/toets.mjs` | ja | `document_koppelen`, `project_documenten` (`:530-539`), `documentatie_bijwerken` (`:567-572`) |

De toets van Voortgang laadt `leesXlsx` en `maakXlsx` uit `werk/engineering.mjs` (`voortgang/toets.mjs:8`); `maakXlsx` kan daarvoor een sheet met meer tabbladen maken (`werk/engineering.mjs:248`). Tot 21 december 2026 stonden de toetsen van `werk/engineering.mjs` bij Projecten.

Van de toetsbestanden zijn alleen de kopregels van de blokken en de genoemde regels gelezen.

## Wat de toetsen niet dekken, voor zover te zien

- Geen toets gevonden voor `scripts/neryx-box.mjs`, de schermen `docProfiel`, `docLive` en `docLaag`, eigen groepen en de PDF-laag `documentHtml` op zich.
- Geen toets gevonden die nagaat dat het deel Plekken in het installatierapport de notitie toont (zie [knelpunten](knelpunten.md)).
- Of `werk/toets-projectdoc.mjs` de rem van Neryx (60 per uur) en een ingetrokken box toetst, is niet nagegaan `[onbekend]`.
