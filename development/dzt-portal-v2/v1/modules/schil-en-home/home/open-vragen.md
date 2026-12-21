# Home: open vragen

**Module:** [Home](home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Welke vorm van Home is de bedoelde: de oude, de nieuwe of de persoonlijke? De code houdt ze alle drie aan (`portaal/portaal.js:475`, `portaal/portaal.js:496`).
2. Is Kies je dashboard bewust uit het menu gehaald, of is de regel per ongeluk in een commentaar beland (`dzt-schil.js:684`)? Is de keuze van het team al gebruikt?
3. Hoort de groep Privé een dashboard te hebben, of is de link `#sectie/prive` niet bedoeld (`dzt-schil.js:663`, `sectie/sectie.mjs:14`)?
4. Wat is de bedoeling met posts in review: één status of alle (`sectie/sectie.mjs:146`, `volgende/volgende.mjs:47`)?
5. Geldt de zin "ook voor de eigenaar dicht" nog voor het portaal, nu `/command` en de paden onder `/api/` er voor de eigenaar open staan (`portaal/toets.mjs:38`, `server.mjs:1258`, `server.mjs:1587`)?
6. Tellen de schermen in `portaal/portaal.js` (Profiel, Team, Feedback, Notities, HR en de rest) als onderdeel van Home, of van de module van hun route? In deze beschrijving staan ze bij Home omdat de code hier staat.

## Buiten de code

7. De stand in productie van `portaal.offline`, `portaal.offline.team`, de sleutels per account, `home.dagproef.account:<id>` en `sales.eigen_pipeline`.
8. Welke rollen in productie de rechten uit [Wie mag wat](home.md) hebben.
9. Hoe vaak Home en de secties worden geopend en wat de vele verzoeken per lading de server kosten (knelpunt 4 en 5).
10. De plannen waar het commentaar naar verwijst (`plannen/portaal-beta-4nov.md`, `plannen/dashboards-opschonen-19nov.md`, `plannen/portaal-home-upgrade-29nov.md`, `plannen/portaal-offline-17nov.md`, `plannen/command-schermen-naar-portaal-1dec.md`): niet in de repo.

## Niet onderzocht

11. De CSS in `portaal/portaal.html` (alleen de regels 284-288 zijn gelezen).
12. Het eind van lange regels in `portaal/portaal.js` vanaf regel 1300 (gelezen tot 210 à 520 tekens per regel) en de regels 2593-2715 van het scherm HR (alleen de aanroepen van routes).
13. De routes van andere modules waar de schermen op lezen en schrijven; daarmee ook of elke knop op het scherm door de server wordt toegelaten voor de rol die hem ziet.
14. `dztOffline`, het menu en de vensters in `dzt-schil.js`; `inbox.js`; `schilwerker.js`; `mailweergave.js`.
15. De beweringen in `portaal/toets.mjs` en `sectie/toets.mjs` regel voor regel.
16. `portaalPlek` in `app.js`: welke schermen van Command naar welke hash van Home sturen.
