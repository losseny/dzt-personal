# Zoeken en inbox: open vragen

**Module:** [Zoeken en inbox](zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. De kop van zoeken verwijst naar een sectie "Zoeken en inkoopfacturen" die niet in `CLAUDE.md` van de repo staat (`zoek/zoek.mjs:2`). Waar staat dat besluit?
2. Het plan van de inbox staat buiten de repo (`migraties/1080-inbox.sql:1`, `inbox/routes.mjs:2`). De kop noemt een keuze "I5" voor de 30 dagen (`inbox/routes.mjs:3`). Wat staat er verder in dat plan dat niet is gebouwd?
3. Is het de bedoeling dat een gebruiker op het portaal geen notities, offertes, facturen en mail kan zoeken, ook als hij ze mag zien (`zoek/zoek.mjs:20-22`)?
4. Is het de bedoeling dat een privétodo als antwoord in `command_receipt` blijft staan ([knelpunten](knelpunten.md), punt 1)?
5. Moet een afgevinkte todo na vandaag nog ergens te zien zijn ([knelpunten](knelpunten.md), punt 2)?
6. Wat is DZT Werkvelden precies en wie gebruikt het venster met `?werkvelden` (`inbox/inbox.js:410-414`)?

## Buiten de code (de stand in productie)

7. De stand van de flags `werk`, `learning` en `learning.kennis`; daarvan hangt af of projecttaken, tickets en de kennisbank doorzocht worden en of de knop Project bij een todo er staat.
8. Hoeveel regels er in `inbox` staan en hoeveel daarvan ouder zijn dan 30 dagen ([knelpunten](knelpunten.md), punt 14).
9. Of de rem op zoeken ooit wordt geraakt.
10. Of de extensie `unaccent` en de indexen uit de drie migraties in productie staan zoals in de migraties.

## Niet onderzocht

11. Of in Command binnen het portaal twee luisteraars op Ctrl+K reageren: `zoek/scherm.js:63-70` en `dzt-schil.js:1280-1282` zetten er allebei een en `index.html` laadt beide scripts (`index.html:1874`, `index.html:1887`). In die stand zijn de knoppen van het zoekvenster van Command verborgen of weggehaald (`index.html:1839`, `app.js:152`), maar de sneltoets van `zoek/scherm.js` niet. Welk venster dan opent, is niet vastgesteld.
12. Hoe de sloten per host en rol in `server.mjs` precies werken; alleen de namen `zoek`, `inbox` en `eigentodo` in de lijsten zijn gelezen.
13. Wat de server bij een fout van `GET /api/zoek` logt (de kop zegt: alleen het pad zonder query, `zoek/zoek.mjs:23`).
14. De code van de andere modules die een melding maken: alleen de regel van de aanroep is gelezen ([koppelingen](koppelingen.md)).
15. De opmaak van het belletje en het venster in `dzt-app.css`, ook die voor de telefoon.
16. Hoe een datum uit de database in het antwoord van `GET /api/inbox` staat; het scherm vergelijkt `deadline` als tekst met de datum van vandaag (`inbox/inbox.js:328`).
17. Of de rollen `finance` en `kantoorscherm` het belletje krijgen: de route weigert alleen de agent (`inbox/routes.mjs:8`); de sloten van de server zijn hiervoor niet nagelezen.
18. De toetsen zijn niet uitgevoerd; van de toetsbestanden zijn alleen de koppen van de blokken gelezen.
