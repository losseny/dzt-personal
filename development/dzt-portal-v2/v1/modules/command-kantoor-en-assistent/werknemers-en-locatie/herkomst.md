# Werknemers en locatie: herkomst

**Module:** [Werknemers en locatie](werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 16 oktober 2026 | Dennie | besluit | Werktijd 09:00 tot 17:30; om 17:30 begint de rust | `locatie/kern.mjs:11`; `docs/plan-locatie-assistent.md` §0.15 |
| 20 oktober 2026 | Dennie | gezegd | *"ok ik wil nog 1 stap verder, location based. dattie weet wanneer ik thuis ben of op kantoor of waar dan ook"* | `locatie/kern.mjs:2-3`; `CLAUDE.md` (Thuis, kantoor of weg) |
| 20 oktober 2026 | Dennie | besluit | Zijn keuzes voor fase 0 staan in de root-`CLAUDE.md` onder "Thuis, kantoor of weg"; dat bestand staat buiten deze repo `[onbekend]` | `locatie/kern.mjs:3` |
| [onbekend] | Dennie | gezegd | De stand vervalt "na een dag" | `locatie/kern.mjs:16`; `docs/plan-locatie-assistent.md` §0.15 |
| [onbekend] | Claude | regel | Weg pas na 5 minuten, net boven de 3 minuten van iOS, niet op een toestel getoetst; rem van 30 seintjes per uur; opruimen elk uur | `locatie/kern.mjs:15`, `locatie/kern.mjs:17`; `docs/plan-locatie-assistent.md` §0.15 |
| [onbekend] | Dennie | besluit | Avondstand: *"niets dringends tenzij echt urgent"* (open vraag 4) | `index.html:426`; `docs/plan-locatie-assistent.md` §0.14 |
| 15 oktober 2026 | Dennie | gezegd | *"urgent want = geld"*: urgent of Priority High blijft zichtbaar in de avondstand (`data-echt`) | `app.js:8372` |
| 24 november 2026 | Dennie | besluit | AI-werknemers: K1 tot en met K4 volgens advies, K5 niet; een regel, geen AI | `migraties/1293-werknemers.sql:1-3`; `CLAUDE.md` (AI-werknemers) |
| 24 november 2026 | Dennie | gezegd | *"ik wil altijd een mogelijk volgende stap"*, *"een soort ketting"* | `werknemers/kern.mjs:105`; `portaal/portaal.js:1762` |
| 24 november 2026 | Dennie | gezegd | *"kleinere tekens, meer informatie, soort assistent mensen gevoel"* | `portaal/portaal.js:1761-1762` |
| 24 november 2026 | [onbekend] | besluit | De kaart opent de sessie via de Remote Control-id; van de knoppen alleen de labels (migratie 1295) | `migraties/1295-werknemers-link.sql:1-2` |
| 24 november 2026 | [onbekend] | regel | Het belletje begint uit en gaat pas na de proefweek aan | `migraties/1293-werknemers.sql:40` |
| 25 november 2026 | Dennie | gezegd | *"wat visueler, duidelijker ook wie wat doet"*: het team als rij gezichten, een kleur per collega, een werkgebied en de ketting als balk | `portaal/portaal.js:1762-1763` |
| [onbekend] | Dennie | besluit | Het service token en de policy op Cloudflare Access voor een andere werkplek zet hij zelf | `CLAUDE.md` (AI-werknemers, een andere werkplek) |
| 15 december 2026 | Dennie | besluit | Herinnering bij aankomst op kantoor: *"ja bouwen"*; alleen push naar zijn toestellen, nooit mail | `locatie/herinnering.mjs:2-3`; `migraties/1475-kantoor-herinnering.sql:1-3` |
| 15 december 2026 | [onbekend] | waarneming | Pand is geen bron voor aankomst: het kent geen gebeurtenis per persoon | `locatie/herinnering.mjs:6` |
| 20 december 2026 | [onbekend] | regel | Het opruimen van de sessies van elke minuut naar elk uur, in de taak `opruimen` | `werknemers/routes.mjs:103`; `CLAUDE.md` (wekken in plaats van peilen) |

Het plan van de werknemers (`plannen/ai-werknemers-dashboard-24nov.md`) staat buiten deze repo en is niet gelezen (`migraties/1293-werknemers.sql:1`).
