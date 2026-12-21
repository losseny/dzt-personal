# Kantoor-motor: verschillen tussen documentatie en code

**Module:** [Kantoor-motor](kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `docs/module-kantoor-opdracht.md:65` en het commentaar `server.mjs:1806`: de motor tikt elke 3 s | De taak tikt elke seconde (`kantoor/motor.mjs:1184`, `kantoor/motor.mjs:1207`) |
| `docs/module-kantoor-opdracht.md:60` en `docs/module-kantoor-opdracht.md:89`: `/api/kantoor` staat in `NIET_LOKAAL`, geen mail, deals of kosten op het toestel | Alleen `?alleen=schrijft` staat op die lijst; de andere GET-antwoorden worden op het toestel bewaard (`app.js:6517-6519`, `app.js:5138`) |
| `docs/module-kantoor-opdracht.md:63`: de routes in `kantoor.mjs` | De routes staan in `kantoor/routes.mjs` (`server.mjs:187`) |
| `docs/module-kantoor-opdracht.md:32-33`: de Board met zes leden | `BOARD` heeft acht leden (`kantoor/kern.mjs:215-225`) |
| `CLAUDE.md` (Kantoor: niets gebeurt zonder Dennies Ja): de pushes aan de eigenaar blijven intern zonder Ja; `CLAUDE.md` (Leveranciersofferte binnen): met `kantoor.push.offerte` ook een push | De server geeft de motor `push: null`; de offerte- en dossierpushes gaan niet (`server.mjs:1814-1816`, `kantoor/motor.mjs:1128`, `kantoor/motor.mjs:1153`) |
| `CLAUDE.md:1004-1007` (Je dag): de samenvatting maakt het model op de achtergrond met `kantoor.motor` aan | `metDagzin` staat standaard uit en `server.mjs` zet hem niet; de dagzin wordt in productie niet gemaakt (`kantoor/routes.mjs:46-50`, `server.mjs:603-605`) |
| `kantoor/routes.mjs:2-3`: alleen voor de eigenaar via `cc.eigenaar` en het e-mailadres | Klopt voor `/api/kantoor`; `GET /api/boardtips` mag ook de agent (`server.mjs:380`, `kantoor/tips.mjs:411`) |
| `migraties/301-ketens.sql:2`: `zelf` = de medewerker doet het | `zelf` bestaat in de code niet meer en telt als voorstellen (`kantoor/kern.mjs:469`, `kantoor/kern.mjs:476-478`); de database staat `zelf` nog toe (`migraties/301-ketens.sql:7`) |
| `migraties/201-kantoor.sql:20`: de wachtrij kent een overleg | Geen code schrijft `overleg`; `keurOverleg` wordt buiten de toets niet aangeroepen (`kantoor/kern.mjs:822`) |
| Commentaar `kantoor/linear.mjs:42`: toewijzen aan twee collega's | De functie aanvaardt drie (`kantoor/linear.mjs:13`, `kantoor/linear.mjs:45`); de keuring van een modelvoorstel twee, Aanpassen drie (`kantoor/kern.mjs:605`, `kantoor/kern.mjs:732`) |
| `CLAUDE.md` (Kantoor: niets gebeurt zonder Dennies Ja): de uitzonderingen opvolgconcept en de offerte uit het dossier gaan met hun beleid vanzelf | Niet in deze module gevonden; hoort bij Kantoor-hulp `[alleen documentatie]` voor deze module |
| `kantoor/bronnen.mjs:6`: de boekhouder leest `teBeoordelen` | De bron is een vaste lege lijst (`kantoor/bronnen.mjs:317`) |
| Commentaar `kantoor/motor.mjs:9-10`: nieuwe Linear-issues bij support | Met `werk.schrijver` aan komen ze uit `werkitem` en heet de melding "Nieuw in Service" (`kantoor/bronnen.mjs:35-37`, `kantoor/motor.mjs:1116`) |
| `docs/module-kantoor-opdracht.md:49`: de wekelijkse LinkedIn-lijst van marketing komt via een eigen route in plaats van `kantoor:bericht` | `scripts/kantoor-bericht.mjs` en `npm run kantoor:bericht` bestaan nog en het commentaar noemt die lijst als gebruik (`scripts/kantoor-bericht.mjs:2-3`, `package.json:75`); de leads komen binnen via het script `npm run kantoor:leads`, niet via een route (KTM-41, `scripts/kantoor-leads.mjs:1-4`). Welke weg de geplande taak in productie gebruikt, is `[onbekend]` |

Niet als verschil gevonden in de gelezen secties: Zoek uit (`CLAUDE.md:910-918`), de stem (`CLAUDE.md` Voorlezen met een eigen stem), de leads na verbinden en de trechter (`CLAUDE.md` Sales en marketing) en het uitzetten van Vraag DZT van oktober (`CLAUDE.md:1962`) komen overeen met de code.
