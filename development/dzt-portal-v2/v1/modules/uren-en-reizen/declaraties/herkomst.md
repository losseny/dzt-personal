# Declaraties: herkomst

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten alleen zoals ze in de bron staan. Waar een citaat een naam van een externe ontvanger bevat, staat alleen de strekking.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 13 oktober 2026 | niet genoemd | regel | Module 3B: een bon bij een dag met foto of PDF; privé voorgeschoten is te vergoeden, zakelijk betaald levert de medewerker niets op; volgens het bouwplan moeten die twee opvallend verschillen; zelfde weekslot als uren en ritten | `migraties/019-declaraties.sql:1-3`; `CLAUDE.md` (Declaraties (module 3B) en toegang per persoon (13 okt 2026)) |
| 13 oktober 2026 | niet genoemd | regel | Toegang per persoon: de module Ritten en bonnen kan per persoon uit; aanzetten boven de rol kan niet | `hulp.mjs:40-47`; `CLAUDE.md` (Declaraties (module 3B) en toegang per persoon (13 okt 2026)) |
| 14 oktober 2026 | Dennie | besluit | Correctie na goedkeuring: "beoordelaar, met reden", zoals bij uren | `hulp.mjs:70-71`; `CLAUDE.md` (Ritten en bonnen: correctie en doorbelasten (14 okt 2026)) |
| 14 oktober 2026 | Dennie | besluit | Bonnen doorbelasten: "excl. btw + opslag %" | `migraties/025-bonnen-doorbelasten.sql:1` |
| 15 oktober 2026 | Dennie | gezegd | "als je auto kiest ... dat je dan parkeerbon moet kiezen om die te kunnen declareren" | `migraties/028-rit-parkeerbon.sql:1-2` |
| 20 november 2026 | niet genoemd | regel | Opslaan in het bonvenster bevestigt een klaargezet concept uit de reiskosten | `declaraties.mjs:101`; `migraties/1270-reiskosten-buitenland.sql:9` |
| 24 november 2026 | `[onbekend]` | regel | Met een reisbudget gaat een bon van het budget af en nooit apart op de factuur | `declaraties.mjs:52` |
| 25 november 2026 | Dennie | besluit | Bonnen inleveren ook in de Uren-app: "Bouw maar" | `urenapp/urenapp.js:211-213` |
| 25 november 2026 | niet genoemd | regel | Ritten en bonnen (en dus Bonnen: akkoord) staat in de Uren-app, voor wie het in Command ook zag | `dzt-schil.js:681-683`; `urenapp/urenapp.js:1621-1622` |
| 27 november 2026 | Dennie | gezegd | "75 per dag"; onder 75 mag gebundeld naar de twee ontvangers, daarboven een mail aan hem voor akkoord; "De bundel mag vanzelf weg als het allemaal geaccordeerd is." | `declaraties/bundel.mjs:2-4` |
| 27 november 2026 | niet genoemd | regel | Een regel, geen AI; een smalle uitzondering op versturen alleen op de klik van de eigenaar | `declaraties/bundel.mjs:4-5`; `migraties/1321-declaratie-akkoord.sql:2` |
| 27 november 2026 | Dennie | besluit | Claude mocht de adressen van de twee ontvangers instellen en de schakelaar aanzetten; Claude zette ze in de migratie | `migraties/1321-declaratie-akkoord.sql:27-28`; `CLAUDE.md:3020` (de sectie over het akkoord tot € 75 en de bundel, 27 nov 2026) |
| 27 november 2026 | niet genoemd | regel | Bonnen gaan vanaf 17 november 2026 alleen nog via de bundel: niet meer in de payroll-ronde en niet meer in de salarisexport van de ritten | `declaraties/bundel.mjs:24`; `payroll/payroll.mjs:15`; `ritten.mjs:159-161` |
| 30 november 2026 | Dennie | besluit | Verzending als eigen soort bon, onder het reisbudget (keuzes volgens advies) | `migraties/1325-reiskosten-tab.sql:1-5` |
| 1 december 2026 | Dennie | gezegd | Command uit beeld: "ik wil dat alle voorstellen ook uit command gaan ... zo simpel mogelijk"; op het portaal opent een scherm dat het portaal zelf heeft, daar | `app.js:112-113` |
| 19 december 2026 | Dennie | gezegd | "wil je command migreren naar portal"; `app.dztechnologies.dev` stuurt door naar het portaal | `app.js:116`, `app.js:123-124` |
