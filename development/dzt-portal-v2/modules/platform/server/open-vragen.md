# Server: open vragen

**Module:** [server](server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden, wat buiten de code ligt en wat niet is onderzocht.

## Voor Dennie of Losseny

1. Welke adressen worden nog gebruikt? `PUBLIEK_OUD` en `URENMCP_OUD` blijven volgens het commentaar open tot iedereen is overgezet (`server.mjs:224-227`, `server.mjs:271-273`). Is dat gebeurd?
2. Blijven de losse adressen per schil (Learning, Service, Projecten, Sales, Uren) naast het portaal bestaan? Het commentaar van 24 november 2026 en 20 december 2026 zegt dat alles van Command naar het portaal moet (`server.mjs:1399-1401`, `server.mjs:310`); over de andere adressen zegt de code niets.
3. Hoort de grens van drie mutaties mee te groeien met de pool van 15? Het commentaar laat het open (`server.mjs:1120`, `server.mjs:1707`).
4. Is `GET /api/audit` bedoeld voor een scherm dat er nog niet is, of alleen voor gebruik buiten de schermen om (SRV-31)?
5. Hoort er een route te zijn om een taak te wijzigen of op inactief te zetten (`server.mjs:914-919`)? Hoe gebeurt dat nu?
6. In `herkomst.md` staat bij een deel van de regels `[onbekend]` als degene die besloot: het commentaar noemt een datum maar geen naam (onder meer `server.mjs:1117`, `server.mjs:1303`, `server.mjs:1777`). Wie besloot dat?

## Buiten de code (de stand in productie)

7. Welke sleutels staan in `config.json`? Het bestand staat buiten git (`.gitignore:2`). Daarvan hangt af welke adressen bereikbaar zijn (zonder AUD geeft een adres 503, `server.mjs:428-437`) en of de tweede luisteraar voor de voordeur draait (`server.mjs:1796`).
8. In welke stand staat het tweede slot van de eigenaar: uit, schaduw of aan (`server.mjs:1530-1540`)? De stand staat niet in `server.mjs`.
9. Loopt de nette afsluiting ooit in productie? Het commentaar zegt dat de Windows-taak en `herstart.mjs` het proces zonder sein doden (`server.mjs:1777-1779`).
10. Waar komt de uitvoer van het proces terecht en hoe lang blijft die bewaard? De map `logs/` staat in `.gitignore:9`; wie het log schrijft en opruimt staat niet in de bronnen van deze module (module uitrol-en-bewaking).
11. De tunnel, de Access-apps en hun lijsten van e-mailadressen staan bij Cloudflare en in een bestand buiten de repo (`CLAUDE.md:605`). Welke hostnamen de tunnel werkelijk naar poort 8096 stuurt is in de code niet te zien.
12. Welke processen op de machine kunnen `127.0.0.1:8096` bereiken en gelden daarmee als de eigenaar (`server.mjs:426`)?
13. Welke vlaggen staan in productie aan? `GET /api/schakelaars` toont ze (`server.mjs:680-683`); de code geeft alleen de beginwaarden uit de migraties.
14. Hoe groot zijn de antwoorden van `GET /api/lijsten` en hoe vaak wacht een mutatie op een beurt? Daar is geen meting van in de code.

## Niet onderzocht

15. De lijsten van paden per host en per rol zijn gelezen maar niet pad voor pad vergeleken met de routes van de modules. Of er routes zijn die op een adres horen te bestaan en er 404 geven, of andersom, is `[onbekend]`. Dit is werk voor het vervolgonderzoek, samen met de modules identiteit en schil.
16. Van `server.mjs:1831-2411` (de achtergrondtaken) zijn de aanmeldingen gelezen en de regels waar [achtergrondtaken](achtergrondtaken.md) naar wijst; de voorwaarden binnen elk blok (vlaggen, tijdstippen, wat er in het log komt) zijn niet per taak nagelopen. Dat hoort bij de module van elke ronde.
17. `package-lock.json` is niet verder gelezen dan de eerste dertig regels. Welke versies van afhankelijkheden vastliggen en of `npm audit` op het meetpunt iets meldt is `[onbekend]`; in de repo is niets uitgevoerd.
18. De modules die de server aansluit zijn niet gelezen: `access.mjs`, `google-login.mjs`, `eigenaarslot/slot.mjs`, `achtergrond.mjs` (alleen `SOORT` en `ruimOp`), `geheimen.mjs`, `productieslot.mjs`, `adresteller.mjs` (alleen de kop).
19. De plannen waar het commentaar naar wijst (`plannen/…` en een bestand in de thuismap van de eigenaar, `server.mjs:310`, `server.mjs:1511`) staan buiten de repo en zijn niet gelezen.
20. Of andere modules een eigen CSV-functie of eigen keuringen hebben naast `csv` en `hulp.mjs` is niet nagegaan.

## Indeling

21. `adresteller.mjs` staat in `aanpak/indeling.md` bij module ritten-en-reiskosten. Het bestand telt verzoeken per host (`adresteller.mjs:1-4`) en wordt alleen door het opstartblok van de server aangesloten (`server.mjs:1770-1773`); met ritten of adressen van klanten heeft het niets te maken. Het hoort eerder bij deze module of bij uitrol-en-bewaking.
22. De vijf urenroutes, de routes voor accounts en de routes voor stamdata staan in `server.mjs` en daarmee in de bronnen van deze module. De urenroutes zijn beschreven bij module uren (SRV-30 wijst erheen). Accounts (SRV-32) raakt aan module identiteit en stamdata (SRV-33) aan de modules klanten en projecten; ze zijn hier beschreven omdat ze bij geen andere module in de bronnen staan. Of dat de goede plek is, is een keuze voor wie de indeling beheert.
