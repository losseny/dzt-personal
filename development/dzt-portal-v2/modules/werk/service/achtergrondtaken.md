# Service: achtergrondtaken

**Module:** [Service](service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit de lijst `SOORT` in `achtergrond.mjs` (`achtergrond.mjs:43-47`) en [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `werk-spiegel` | regel | `15 * 60_000` | Voor de overstap: de Linear-spiegel (SVC-54) en de bijlagen (SVC-55). Na de overstap: de brug (SVC-57), het ticket na 30 minuten en het leren van tickets (SVC-37, SVC-36), stil is dicht (SVC-38) en de bijlagen. Met `werk` uit niets | `server.mjs:2059-2064`, `werk/spiegel.mjs:334-344` |
| `werk-intake` | regel | `60e3` | Mail uit de supportmailbox wordt ticket, regel bij een ticket of ruis (SVC-29) | `server.mjs:2203-2207`, `werk/support.mjs:192` |
| `support-escalatie` | regel | `5 * 60e3` | De escalatie van tickets zonder eigenaar (SVC-42, SVC-43) en daarna de ochtendbundel (SVC-44) | `server.mjs:2147-2154`, `werk/escalatie.mjs:119`, `werk/escalatie.mjs:188` |
| `werk-push` | regel | `60e3` | Push bij een ticket op je naam (SVC-47) | `server.mjs:2136-2140`, `werk/push.mjs:21` |
| `werk-terugkerend` | regel | `3600e3`, niet voor 07:00 | Terugkerende tickets maken (SVC-24) | `server.mjs:2160-2165`, `werk/terugkerend.mjs:19` |
| `werk-stagepool` | regel | `3600e3`, niet voor 07:00 | De melding na 30 dagen in de pool (SVC-51) | `server.mjs:2167-2172`, `werk/stagepool.mjs:55` |
| `triage` | regel | `15 * 60_000`, alleen 07:00 tot 20:00 | De triagezeef van Linear (SVC-60) | `server.mjs:2084-2089`, `triage/ronde.mjs:56` |

De taak `werk-overdracht` (`server.mjs:2155`) staat in dezelfde rij maar hoort bij de module projecten (`werk/overleg.mjs`).

Handmatige commando's (geen achtergrondtaak): `npm run werk -- overstap | vergelijk | spiegel | brug | antwoord | intake | push | terugkerend | storing | bijlagen | stand | aan | uit` (`scripts/werk.mjs:52-53`, module uitrol-en-bewaking; `storing opruimen` zet de open tickets uit monitoringmail eenmalig op Geannuleerd, `scripts/werk.mjs:32-33`); `npm run escalatie -- stand | aan | schaduw | uit` (`werk/escalatie-schakelaar.mjs:1-17`); `node werk/troubleshoot.mjs stand | uit | eigenaar | team` (`werk/troubleshoot.mjs:290-300`); `npm run triage -- …` (`CLAUDE.md:761`, `[alleen documentatie]`, het script is niet gelezen).

Alle rondes leggen in het log alleen ids, tellingen en codes vast (`server.mjs:2062`, `server.mjs:2087`, `server.mjs:2138`, `server.mjs:2149`, `server.mjs:2163`, `server.mjs:2170`, `server.mjs:2205`).
