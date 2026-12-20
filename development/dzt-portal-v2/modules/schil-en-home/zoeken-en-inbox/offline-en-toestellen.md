# Zoeken en inbox: offline en toestellen

**Module:** [Zoeken en inbox](zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Zoeken

- In Command komen de zoekresultaten nooit in de kopie op het toestel: het pad staat in `NIET_LOKAAL` (`zoek/scherm.js:6`, `app.js:5088`).
- Zonder verbinding toont het zoekvenster van Command "Zoeken werkt alleen met verbinding." (`zoek/scherm.js:41`).
- Het script `/zoek-scherm.js` staat in de lijst van bestanden die de servicewerker van Command vooraf bewaart (`sw.js:12`).

## Inbox

- De servicewerkers van de schillen bewaren het script `/inbox.js` (`werk/sw.js:12`, `urenapp/sw.js:13`, `learning/sw.js:12`, `portaal/sw.js:29`).
- Home neemt `/api/inbox` op in de paden die het toestel bewaart voor lezen zonder verbinding, alleen als offline voor het account aan staat (`portaal/portaal.js:10-12`, `dzt-schil.js:310`). Het bewaren zelf hoort bij de module schil.
- Het belletje heeft geen wachtrij. Mislukt op gelezen zetten, dan vangt het scherm de fout af en gebeurt er niets (`inbox/inbox.js:81`). Mislukt wegvegen, dan komt de regel terug met een melding (`inbox/inbox.js:173-174`).
- Mislukt het ophalen, dan blijft de teller staan tot de volgende keer (`inbox/inbox.js:79`).
- Op de telefoon: vegen naar rechts haalt een regel weg (`inbox/inbox.js:142-166`); de sluitknop is een kruis (`inbox/inbox.js:278-282`). De opmaak voor kleine schermen staat in het gedeelde stijlblad en is hier niet gelezen `[onbekend]`.

## Eigen todo's

- Home neemt `/api/eigentodo` op in de paden voor lezen zonder verbinding (`portaal/portaal.js:12`).
- Schrijven zonder verbinding is er niet: het paneel toont de fout van de mislukte aanroep (`portaal/portaal.js:976`). `CLAUDE.md` noemt offline schrijven op Home (eigen todo) als nog niet gebouwd (`CLAUDE.md:2390`, sectie "Het portaal offline, fase 2: openen en lezen zonder verbinding (17-19 november 2026)") `[alleen documentatie]`.

## Botsingen

- Twee toestellen van dezelfde gebruiker: de routes van de inbox werken met voorwaarden in de update, zonder versienummer (`inbox/routes.mjs:58-59`, `inbox/routes.mjs:65`). Een todo heeft geen `row_version`; de laatste schrijver wint per veld dat hij meestuurt (`eigentodo/routes.mjs:43-44`).
