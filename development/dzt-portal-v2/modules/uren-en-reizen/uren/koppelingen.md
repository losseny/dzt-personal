# Uren: koppelingen

**Module:** [Uren](uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Andere modules**

- Ritten en reiskosten (`ritten.mjs`, `reiskosten.mjs`, `ritnalopen.mjs`, `vertrekadres.mjs`): de Uren-app schrijft de rit bij een uur via `POST /api/ritten` en leest `GET /api/ritten`, `GET /api/ritafstand` en `GET /api/mijnvertrekadres` (`urenapp/routes.mjs:85`, `urenapp/urenapp.js:288`, `urenapp/urenapp.js:1039`); Ritten gebruikt `weekOpen` en `amsterdamDatum` uit `uren.mjs` (`ritten.mjs:15`); Ritten nalopen gebruikt `agendaSuggesties` en `fysiekePlek` (`ritnalopen.mjs:11`); de import gebruikt `csvRijen` uit `ritten.mjs` (`urenimport.mjs:16`). De Uren-app toont de schermen Ritten en bonnen en Ritten nalopen uit `ritten/schermen.js` (`urenapp/urenapp.js:1625-1628`).
- Declaraties: de Uren-app toont en schrijft bonnen via `/api/declaraties` (`urenapp/urenapp.js:211-276`, `urenapp/urenapp.js:302`); Declaraties gebruikt `weekOpen` (`declaraties.mjs:9`).
- Verlof (`verlof/`): de Uren-app toont het scherm Verlof en gebruikt verlof in het weekbeeld (`urenapp/urenapp.js:296-299`, `urenapp/urenapp.js:1512-1604`); de herinnering leest `verlof` (`urenapp/herinnering.mjs:26`).
- Payroll: leest `uur` en `uur_week` (`inventaris/03-tabellen.md`, regels 672 en 674); niet gelezen.
- Facturen (`facturen.mjs`): een uur met `uur.factuur` of op een `factuur_regel` is niet te corrigeren (`uren.mjs:863-865`); hoe Facturen de goedgekeurde uren en het tarief op de regel gebruikt is niet gelezen `[onbekend]`.
- Team-MCP (`urenmcp/`): schrijft uren via de routes van deze module en gebruikt `PRIVE`, `maandagVan` en `amsterdamDatum` (`urenmcp/mcp.mjs:47`, `server.mjs:1276`); een uur via die weg heeft bron `claude` (`migraties/1111-uren-mcp.sql:2-5`).
- Harvest-import (`harvest.mjs`): schrijft `uur` met de uitzondering `app.import` (`migraties/001-basis.sql:77-81`); niet gelezen.
- Stamdata: `GET /api/lijsten` levert klanten, projecten, taken, de koppeling project-taak en de laatst gebruikte combinaties van de gebruiker zonder gekoppelde reisuren (`server.mjs:527-555`, `server.mjs:540-541`).
- Werk (`werk/routes.mjs`): boekt uren op een ticket via `uurInvoer` en vult `werk_uur` (`werk/routes.mjs:10`); de timer kan een werkitem dragen (`uren.mjs:907`).
- Mail (`mail/werk.mjs`): boekt tijd op een gesprek via `uurInvoer` (`mail/werk.mjs:115-119`).
- Notities en Wispr: gebruiken `projectUitTitel` (`notities.mjs:9`, `wispr/lezer.mjs:24`); `uren.mjs` importeert `voorbereidingUuid` uit `notities.mjs` (`uren.mjs:11`).
- Dag, Vandaag, Team, Kantoor, Kantoorscherm, Wie is waar, Amex, Klanten, Verslag en Scherm gebruiken `PRIVE`, `REIS`, `fysiekePlek`, `agendaSuggesties`, `projectVoorstellen` of `teBeoordelen` uit `uren.mjs` (zie `inventaris/01-modules.md` en de importregels, onder meer `vandaag/open.mjs:11`, `dag/kern.mjs:7`, `kantoor/bronnen.mjs:12`, `amex/amex.mjs:214`). Omgekeerd importeert `uren.mjs` uit `dag/voorbereiding.mjs`, `dag/kern.mjs`, `vandaag/dag.mjs` en `learning/dagplan.mjs` (`uren.mjs:233`, `uren.mjs:426`, `uren.mjs:468`, `uren.mjs:631`).
- Vandaag: de vragen op Open (soort `uurvraag`) komen uit `GET /api/urenvoorstel?vragen=1` (`vandaag/open.mjs:362-365`, `app.js:7749`).
- Learning: de startdatum, het dagplan en de keurder van een stagiair (`server.mjs:678`, `uren.mjs:629`, `uren.mjs:775`).
- Seizoen en Werk: hun pushmeldingen worden in de Uren-app aangezet (`urenapp/routes.mjs:434`, `urenapp/routes.mjs:442`); `mail/mailronde.mjs:21` gebruikt `isWerkdag` uit de herinnering.
- Kantoor: de feedbackknop schrijft via `POST /api/feedback` (`urenapp/urenapp.js:1613`).
- Home: de kaart Vorm leest `GET /api/uren` en `GET /api/weken` (`app.js:3798-3812`).

**Extern**

- Google Agenda: afspraken lezen van de eigen agenda, via `agenda.mjs` (niet gelezen); erheen gaat niets vanuit deze module (`uren.mjs:414`).
- Google OAuth: de koppeling per medewerker (`uren.mjs:1014-1020`, `uren.mjs:1046`).
- Routeberekening: via `GET /api/ritafstand` van de module Ritten (`vertrekadres.mjs:74`); niet gelezen.
- Web Push: de herinnering via `stuurPush` (`urenapp/herinnering.mjs:61`).
- Taalmodel: Zeg het stuurt de zin, de datum en de projectlijst naar het model (`urenapp/routes.mjs:295`, `server.mjs:949`).
- Spraakherkenning van de browser in de Uren-app (`urenapp/urenapp.js:1260-1267`).

**Claude (MCP)**

- De lokale koppeling `mcp.mjs`: `uren_projecten` (`mcp.mjs:53`), `uren_lezen` (`mcp.mjs:69`), `uren_overzicht` (`mcp.mjs:77`), `uren_schrijven` (`mcp.mjs:82`); een dunne laag over de routes van deze module, alleen lezen en nieuwe regels schrijven (`mcp.mjs:1-6`).
- De Team-MCP `urenmcp/mcp.mjs` (andere module): `mijn_projecten`, `mijn_week_lezen`, `uren_schrijven`, `uur_wijzigen`, `reis_schrijven` (`inventaris/08-mcp-tools.md`, regels 63-67).
