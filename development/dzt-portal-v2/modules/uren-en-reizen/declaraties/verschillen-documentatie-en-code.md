# Declaraties: verschillen tussen documentatie en code

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Nr | Wat de documentatie of het commentaar zegt | Wat de code doet | Vindplaatsen |
|---|---|---|---|
| 1 | Privébonnen gaan mee in dezelfde salarisexport als de ritten (`rit_export`). Ook het kopcommentaar van `declaraties.mjs` zegt "zelfde export als de ritten" | De export neemt alleen privébonnen van voor 17 november 2026 mee; latere bonnen gaan alleen via de declaratiebundel. `CLAUDE.md:3058-3059` zegt dat wel | `CLAUDE.md:530`, `declaraties.mjs:3`; `ritten.mjs:159-161` |
| 2 | "+ Bon" per dag bij Mijn uren | In Command staat de knop per dag, maar op het portaal gaat `#uren` naar de Uren-app; daar staat één knop + Bon voor de week en de bonnen per dag | `CLAUDE.md:527`; `app.js:811`, `app.js:121`, `urenapp/urenapp.js:626`, `urenapp/urenapp.js:506` |
| 3 | De opslag "is in te stellen bij Ritten en bonnen" | De opslag staat in Instellingen › Tarieven van Command; Ritten en bonnen verwijst ernaar met een link | `CLAUDE.md:735`; `app.js:3172-3176`, `ritten/schermen.js:146` |
| 4 | De eigenaar klikt in Ritten en bonnen in Command, "ook op `portal.dztechnologies.dev/command#ritten`"; de dagmail linkt daarheen | Op het portaal stuurt Command `#ritten` door naar `/urenapp#ritten`; het blok Bonnen: akkoord staat daar ook, omdat de Uren-app dezelfde schermen gebruikt | `CLAUDE.md:3031`, `declaraties/bundel.mjs:25`; `app.js:121`, `app.js:389-390`, `urenapp/urenapp.js:1621` |
| 5 | Het kopcommentaar noemt de soorten van de mail aan `fleur` via `SOORT` | `SOORT` in `declaraties/bundel.mjs` kent `verzending` niet, die van `declaraties.mjs` wel; een verzendbon staat in de mail met de code `verzending` in plaats van een naam | `declaraties/bundel.mjs:28`, `declaraties/bundel.mjs:104`; `declaraties.mjs:13`, `migraties/1325-reiskosten-tab.sql:6-8` |
| 6 | "Een bon in een bundel ligt vast: aanpassen, weghalen en corrigeren geven 409" | Klopt voor aanpassen, weghalen en corrigeren; ook het koppelen aan een rit geeft 409, omdat het dezelfde `wijzigbaar` gebruikt | `CLAUDE.md:3020` (de sectie over het akkoord tot € 75 en de bundel, 27 nov 2026); `declaraties.mjs:114`, `declaraties.mjs:62` |

Geen verschil gevonden tussen `CLAUDE.md:3020-3060` en `declaraties/bundel.mjs` op de regel, de dagmail, de standen en het commando, behalve punt 4 en 5. `docs/` is niet gelezen voor deze module.
