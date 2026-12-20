# Ritten en reiskosten: open vragen

**Module:** [Ritten en reiskosten](ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Staat het beleid `reiskosten.buitenland` in productie op `schaduw`, `aan` of `uit` (`migraties/1270-reiskosten-buitenland.sql:56`)?
2. Staat de sleutel van de routedienst in productie, zodat de km uit de route komen (`vertrekadres.mjs:26-27`)?
3. Welke km-tarieven en doorbelastingstarieven staan er in productie (`rit_tarief`, `rit_doorbelasting`)? `CLAUDE.md` noemt € 0,25 voor eigen auto vanaf 1 januari 2026 (`CLAUDE.md:517`); de code zet geen waarde (`migraties/016-ritten.sql:28-29`).
4. Gebruikt iemand nog het ritvenster of de wachtrij in Command, nu `#uren` en `#ritten` doorsturen (`app.js:121`)?
5. Moet een rit vastleggen waar hij begon en hoe de km zijn bepaald, zoals het bouwplan vraagt (`docs/DZT-Command-Center-Bouwplan-Claude-Code.md:1233`)? Zie [verschillen](verschillen-documentatie-en-code.md).
6. Is het bedoeld dat te vergoeden in het overzicht ook privébonnen telt die via de declaratiebundel gaan en niet via de ritexport (`ritten.mjs:279`, `ritten.mjs:161`)?
7. Is het bedoeld dat `rit.export` bij admin en finance ligt terwijl de tarieven alleen bij de eigenaar liggen (`migraties/017-ritten-export-factuur-amex.sql:63`, `server.mjs:321-322`)?

## Buiten de code

8. De stand van de rechten per rol in productie: de migraties kopiëren `rit.eigen` en `rit.overzicht` van andere rechten (`migraties/016-ritten.sql:41-42`); wat er in productie staat is `[onbekend]`.
9. Hoeveel ritten, reizen en Amex-regels er zijn en of de grenzen (50 routes per dag, 20000 Amex-regels, 120 dagen mail) in de praktijk worden geraakt `[onbekend]`.

## Niet onderzocht

10. De Amex-functies buiten `ritten.mjs`: `deelIn`, `voorstelRonde`, `agendaProjecten`, `REISACHTIG` (`amex/amex.mjs`), `leesAfschrift` en `pdfWoorden` (`amex/pdf.mjs`), `pasRegelsToe` (`bank.mjs`). Module Bank en AMEX.
11. Wat de module Facturen met `openRitten` doet (`facturen.mjs:16`, `facturen.mjs:193`).
12. De keuring van een rit in de Uren-app (`urenapp/routes.mjs`) en in `POST /api/urenreis`; module Uren.
13. `maakGesprekTodo`, `werkblokVoorstel`, `zetWerkblok` en `VRIJ` (module Mail naar werk).
14. Het koppelen van een parkeerbon en het schrijven van `reis_plek` in `declaraties.mjs` (module Declaraties).
15. Het mechanisme van de wachtrij van Command bij een fout (module Uren, URN-42).

## Verkeerd ingedeeld

16. `adresteller.mjs` staat in [indeling.md](../../../aanpak/indeling.md) bij deze module, maar telt per dag de verzoeken per host voor de server (`adresteller.mjs:1-4`, `adresteller.mjs:10-34`) en wordt in `server.mjs` voor elke route aangeroepen (`server.mjs:1769-1773`). Het heeft niets met ritten te maken en is hier niet beschreven. Het past bij de module `server` of `uitrol-en-bewaking`.
