# HR en offboarding: herkomst

**Module:** [HR en offboarding](hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 29 oktober 2026 | Dennie | besluit | Offboarding: één scherm dat zegt of de overdracht op schema ligt en wat vandaag moet; "beslismachine, geen databank"; de Notion-pagina is de enige bron | `offboarding/kern.mjs:1-4`; `CLAUDE.md`, "Offboarding (HR, 29 oktober 2026)" (`CLAUDE.md:1839-1843`) |
| 29 oktober 2026 | Dennie | regel | Het stoplicht, de deadlines en de laatste werkdag uit de opdracht | `offboarding/kern.mjs:10-11`, `offboarding/kern.mjs:27` |
| 29 oktober 2026 | Dennie | regel | Schrijven alleen het vinkje van één taak, op zijn klik ("zijn klik is het bevel") | `offboarding/routes.mjs:6` |
| 29 oktober 2026 | `[onbekend]` | regel | Offboarding alleen voor de eigenaar in de app of lokaal; nooit de agent | `server.mjs:391-392` |
| 29 november 2026 | Dennie | besluit | HR: "Maak even een HR module met folders voor iedere medewerker met een dossier, leerdoelen, afspraken etc. Via claude te bewerken maar ook zelf toe te voegen. ... HR module is alleen voor mij. In portal" | `migraties/1323-hr.sql:1-2`; ook `hr/routes.mjs:2-3`, `portaal/portaal.js:2517-2519`, `mcp-tools.mjs:641-643` |
| 29 november 2026 | `[onbekend]` | regel | Weghalen is een vlag, nooit DELETE; in de audit alleen ids | `migraties/1323-hr.sql:3-4`, `migraties/1323-hr.sql:24` |
| 2 december 2026 | Dennie | besluit | Plus- en minpunten: "Een soort van puntensysteem dat ik kan zien hoe goed ik iemand vind presteren. ... Maar als een dashboard de harde cijfers noemt, is het op zich wel handig." Geen samengesteld cijfer | `migraties/1333-hr-plus-min.sql:1-5`, `hr/cijfers.mjs:1-3`; het plan `plannen/hr-plus-min-en-cijfers-2dec.md` staat buiten de repo |
| 3 december 2026 | `[onbekend]` | regel | `hr_schrijven` weigert ook in de code een BSN of IBAN | `mcp-tools.mjs:646-647` |
| 19 december 2026 | `[onbekend]` | regel | Contracturen per week en een eigen verlofrecht per jaar in HR, voor Verlof | `hr/kern.mjs:43`, `portaal/portaal.js:2666`, `migraties/1550-verlof.sql:7-13` |
| 19 december 2026 | Dennie | besluit | "laat dingen niet staan": wat alleen op `/command` staat, waaronder Offboarding, komt in het portaalmenu | `dzt-schil.js:688-689`; `docs/command-naar-portaal-19dec.md:25` |

Waar "Dennie" staat, is dat de naam zoals hij in de bron staat. Namen van medewerkers op wie HR of Offboarding betrekking heeft, zijn niet overgenomen.
