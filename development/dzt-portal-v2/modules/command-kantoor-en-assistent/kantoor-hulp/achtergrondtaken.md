# Kantoor-hulp: achtergrondtaken

**Module:** [Kantoor-hulp](kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De soort komt uit `SOORT` in `achtergrond.mjs:38-48`.

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `feedback-kijker` | regel | `15 * 60e3` | Leest de instelling `feedback.ronde` en legt de uitkomst van de laatste feedbackronde vast als `feedback-ronde` (KTH-34) | `server.mjs:2227-2231`, `achtergrond.mjs:48` |
| `feedback-ronde` | ai | geen eigen ronde; via `legVast` | De geplande feedbackronde buiten het portaal, zichtbaar gemaakt door `feedback-kijker` | `server.mjs:2229`, `kantoor/feedback-claude.mjs:13-14`, `achtergrond.mjs:48` |
| `feedback-indeling` | ai | geen eigen ronde; via `legVast` na elke melding | De uitkomst van de indeling door het model (KTH-21) | `kantoor/feedback.mjs:98`, `achtergrond.mjs:48` |
| `kantoor` (module kantoor-motor) | ai (`achtergrond.mjs:39`) | `1000` voor de lus; de meldronde hooguit eens per `60e3` | Draait `meldRonde` met de dossierronde (KTH-04 tot en met KTH-10), de dagmelding (KTH-12), de melding offerte binnen (KTH-14) en de melding offerteaanvraag (KTH-17); `kantoorTik` voert de opdrachten van de calculator uit (KTH-10, KTH-15, KTH-18). Alleen met de flag `kantoor.motor` en niet onder `UREN_PG` | `kantoor/motor.mjs:1188-1207`, `kantoor/motor.mjs:1048`, `server.mjs:1816` |

Buiten de server:

| Taak | Soort | Interval | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| De geplande feedbackronde | AI (Claude) | `[onbekend]`: staat buiten de repo | Gebruikt `node kantoor/feedback-claude.mjs open`, `vandaag`, `zet` en mogelijk `feedback-werk.mjs` (KTH-30 tot en met KTH-33) | `kantoor/feedback-claude.mjs:2-3`, `CLAUDE.md:3997` |
