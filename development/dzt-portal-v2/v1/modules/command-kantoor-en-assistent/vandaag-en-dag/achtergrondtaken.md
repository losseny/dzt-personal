# Vandaag en dag: achtergrondtaken

**Module:** [Vandaag en dag](vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `bundel` | regel | `5 * 60e3` | Eerst de vertrekmelding, dan de bundel van dit moment (op maandag het weekbericht), anders hooguit één urgente melding | `server.mjs:2093-2099`, `meldingen/bundel.mjs:174` |
| `meeting-voorbereiding` | ai | `15 * 60e3` | Tussen 06:00 en 17:00 de voorbereidingsnotities van de meetings van vandaag, met model en onderzoek | `server.mjs:2316-2322`, `server.mjs:1686-1690` |

De soort volgt de inventaris ([inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md), regels 21-22, [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md), regel 72). De inventaris noemt `bundel` ook in `achtergrond.mjs:397`; dat is een toets in dat bestand (`achtergrond.mjs:397`), geen tweede taak.

Op de achtergrond zonder `elke(...)`:

| Wat | Wanneer | Vindplaats |
|---|---|---|
| De kern van mails op Open | na elke bouw van Open, één tegelijk | `vandaag/open.mjs:673` |
| Open opnieuw bouwen met `?stil` | als de laatste lijst ouder is dan 150 s | `vandaag/open.mjs:704` |
| De todo's verversen | als de cache tussen 2 en 10 minuten oud is | `vandaag/todo.mjs:57-62` |
| Voorladen van de todo's na een herstart | bij het starten | `server.mjs:1678` |
