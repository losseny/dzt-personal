# Facturen: verschillen tussen documentatie en code

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:283-285`: grens 1-1-2027 (`UREN_VANAF`), uren en Care van vóór 2027 nooit | `UREN_VANAF` is `2026-11-28` (`facturen.mjs:84-87`) |
| `CLAUDE.md:289`: uitgeven kan pas vanaf 2027 (`EERSTE_JAAR`); commentaar `facturen.mjs:8`: "Uitgeven vóór 2027 kan niet"; `docs/module-6-facturen-opdracht.md:43` idem | Uitgeven kan vanaf `2026-11-28` (`facturen.mjs:84`, `facturen.mjs:510`); `EERSTE_JAAR` komt in geen `.mjs`- of `.js`-bestand voor |
| `CLAUDE.md:37-39`, `docs/module-6-facturen-opdracht.md:57`, `migraties/011-facturen.sql:4`: nummer is jaar plus volgnummer (202701…); `migraties/011-facturen.sql:70-72` en `docs/module-6-facturen-opdracht.md:40`: een teller per jaar | Eén teller met jaar 0 die doorloopt op het hoogste Harvest-nummer (`facturen.mjs:520-525`); zo beschreven in `migraties/1317-harvest-facturen.sql:5-6` |
| Commentaar `toets.mjs:203`: "de echte grens (UREN_VANAF, 2027)" | De grens is `2026-11-28` (`facturen.mjs:84-87`); `toets.mjs:587` noemt wel 28 november 2026 |
| `CLAUDE.md:324`, commentaar `facturen.mjs:5` en `docs/module-6-facturen-opdracht.md:94`, `docs/module-6-facturen-opdracht.md:118`: het portaal verstuurt nooit een factuur | Het scherm van de factuur biedt Versturen… dat via `POST /api/v1/concepten/:id/verstuur` verstuurt, op een klik met bevestiging en 10 seconden Ongedaan (`sales/schermen.js:2097-2140`, `sales/schermen.js:1961-1965`). De routes van deze module zelf versturen niets |
| `CLAUDE.md:314`: Betaald in het overzicht "niet bij Harvest" | Betaald werkt ook voor een Harvest-rij, via `POST /api/harvestbetaling` (`sales/schermen.js:1396-1398`, `facturen.mjs:591`) |
| `docs/module-6-facturen-opdracht.md:135` (AUTH): finance en admin zien facturen; `migraties/015-factuur-mail-betaling.sql:47`: betaling door admin en finance | Alleen het account van de eigenaar houdt de factuurrechten (`server.mjs:322`, `server.mjs:524`); dit staat wel in `CLAUDE.md:481-484` |
| `docs/module-6-facturen-opdracht.md:104`: concept → ter beoordeling → goedgekeurd → uitgegeven | De statussen zijn `concept`, `uitgegeven` en `geannuleerd` (`migraties/011-facturen.sql:29`); er is geen stap beoordelen |
| `docs/module-6-facturen-opdracht.md:52`: een factuur uit een offerte krijgt klant en regels met de omschrijving "Conform offerte OF-…"; hooguit één factuur per offerte | De route roept `maakTermijnFacturen` aan en geeft het aantal termijnen terug (`facturen.mjs:336-339`); de unieke index geldt per offerte en termijn (`migraties/1013-termijnen-en-verwijderen.sql:19-21`). De omschrijving is in `termijnen.mjs` niet nagelezen `[onbekend]` |
| Commentaar `facturen.mjs:275`: "De gecachete lezer van de server (10 min)"; `CLAUDE.md:674`: Harvest-facturen live met 10 min geheugen | De lezer `harvest` leest het archief `harvest_factuur` in de database (`server.mjs:1753-1757`) |
| Commentaar `sales/schermen.js:2071-2072`: dezelfde route als Factuurgegevens bij de klant (`PUT /api/klanten/:id`) | Het venster roept `PUT /api/facturen/:id/klant` aan (`sales/schermen.js:2084`); die route schrijft dezelfde velden met het geldrecht (`facturen.mjs:379-397`) |
| `CLAUDE.md:290-291`: Verkoop als werklijst met Te verzenden, Archief en Geannuleerd | Het scherm heeft de tabs Open, Alle facturen en Te factureren (`sales/schermen.js:1534-1535`); `CLAUDE.md:293` zegt zelf dat het overzicht de werklijst vervangt |
| [inventaris/vlaggen.md](../../../inventaris/vlaggen.md), regel 86: `mcp.factuur` "niet gevonden in code" | De vlag wordt gebruikt in `urenmcp/mcp.mjs:71` (groep `factuur`) |

Niet als verschil gevonden in de gelezen secties: de reservering, de onveranderlijkheid, de creditnota met herfactureren, annuleren met een reden, het factuurvoorstel uit een PO, lijkt dubbel en de waarschuwingen komen op de gelezen punten overeen met de code.
