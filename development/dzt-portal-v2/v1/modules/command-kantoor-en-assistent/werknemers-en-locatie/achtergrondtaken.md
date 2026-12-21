# Werknemers en locatie: achtergrondtaken

**Module:** [Werknemers en locatie](werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `werknemers` | regel (`achtergrond.mjs:44`) | `60e3` | Het belletje: een inbox-regel voor de eigenaar bij een sessie die 10 minuten op Wacht op jou staat; alleen met `werknemers.belletje` aan | `server.mjs:2224`, `werknemers/routes.mjs:111-124` |
| `opruimen` | regel (`achtergrond.mjs:43`) | `3600e3` | Naast het gewone opruimen (`ruimOp`, andere module) ook `werknemersOpruimen`: sessies en gebeurtenissen ouder dan 30 dagen weg | `server.mjs:2208`, `werknemers/routes.mjs:104-108` |
| `locatie-opruimen` | regel (`achtergrond.mjs:44`) | `3600e3` | De stand van de locatie weg na 24 uur zonder seintje, of meteen bij `aanwezig` = `uit` | `server.mjs:2223`, `locatie/routes.mjs:81-84` |

Geen achtergrondtaak, wel automatisch:

- De herinnering bij aankomst op kantoor start vanuit het seintje, niet vanuit een ronde (`server.mjs:1083-1084`, `locatie/routes.mjs:59`).
- De stand van de locatie en de rust worden bij elke lezing uitgerekend; er is geen timer (`locatie/kern.mjs:6`).
- De hook van Claude Code draait op de werkplek bij gebeurtenissen van Claude Code, buiten de server (`werknemers/hook.mjs:3-5`).
