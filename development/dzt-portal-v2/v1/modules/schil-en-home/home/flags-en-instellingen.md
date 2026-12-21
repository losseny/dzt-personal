# Home: flags en instellingen

**Module:** [Home](home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `portaal.offline` | Home (en Learning) bewaren hun laatste stand op het toestel; Home zet de werkers van de modules klaar. Alleen voor de eigenaar zolang de teamvlag uit staat | false | `migraties/1194-portaal-offline.sql:6`, `server.mjs:664` |
| `portaal.offline.team` | Samen met `portaal.offline`: offline voor iedereen | false | `migraties/1194-portaal-offline.sql:7`, `server.mjs:664` |
| `portaal.offline.account:<id>` | Samen met `portaal.offline`: offline voor één account | geen rij in een migratie gevonden | `server.mjs:663-664`, `scripts/uren.mjs:54` |
| `home.dagproef.account:<id>` | De persoonlijke Home voor het account van de eigenaar | geen rij in een migratie; het script maakt de rij | `server.mjs:670-672`, `scripts/uren.mjs:46-50` |
| `sales.eigen_pipeline` | Het veld `kansen` in `GET /api/ik` en daarmee het scherm Kansen (de vlag hoort bij Sales) | false | `migraties/006-koppelingen-en-flags.sql:9`, `server.mjs:666` |

De stand van deze sleutels in productie is `[onbekend]`.

Velden in `GET /api/ik` waar de schermen op sturen: `portaal_offline`, `homeDagproef`, `command`, `kansen`, `teambord` (`server.mjs:664-672`), verder `permissies` en `rol` (`portaal/portaal.js:248`, `portaal/portaal.js:2771`).

## Vaste grenzen in de code

| Wat | Waarde | Vindplaats |
|---|---|---|
| Wachttijd per bron in de twee routes | 8000 ms | `sectie/sectie.mjs:15`, `volgende/volgende.mjs:12` |
| Weken in een reeks; maanden in een grafiek | 8; 8 | `sectie/sectie.mjs:15`, `sectie/sectie.mjs:32` |
| Namen van secties in de route | `werk`, `sales`, `bedrijf`, `communicatie`, `team` | `sectie/sectie.mjs:14` |
| Grafieken per sectie op het scherm | hooguit 2 | `portaal/portaal.js:2474` |
| Vandaag te doen: zichtbaar zonder uitklappen | 5 | `portaal/portaal.js:415` |
| Rode regels in de rustige Home | hooguit 3 | `portaal/portaal.js:420` |
| Wacht op jou; Deze week | hooguit 8; hooguit 8 | `portaal/portaal.js:366`, `portaal/portaal.js:444` |
| Een voorstel telt als oud | ouder dan 7 dagen | `portaal/portaal.js:169-170` |
| Een taak valt weg bij een deadline | meer dan 7 dagen voorbij | `portaal/portaal.js:297-299` |
| Terugval voor de weeknorm | 2400 minuten | `portaal/portaal.js:312` |
| De weg-rij: wachten voor verwerken | 5000 ms | `portaal/portaal.js:1085` |
| Aftellen bij versturen of verwijderen | 10 seconden | `portaal/portaal.js:1995`, `portaal/portaal.js:2175` |
| Notitie: bewaren na de laatste wijziging | 1500 ms | `portaal/portaal.js:2281` |
| Zoeken in Notities; in Strategie | 300 ms; 400 ms | `portaal/portaal.js:2233`, `portaal/portaal.js:2505` |
| Profielfoto | 256 pixels, JPEG; invoer tot 25 MB | `portaal/portaal.js:1285-1290` |
| Foto van een notitieblok | hooguit 2000 pixels | `portaal/portaal.js:2298` |
| Een afspraak is dichtbij (persoonlijke Home) | binnen 15 minuten | `portaal/portaal.js:686` |
| De kaart Meldingen: Later | 14 dagen | `portaal/portaal.js:1249` |
| Teller op de knop Volgende | boven 99: `99+` | `dzt-schil.js:1044` |
| Borden in Kies je dashboard | 15; opmerking 500 tekens | `kies/scherm.js:35-36`, `kies/scherm.js:109` |
| Kies je dashboard op de server | `BORDEN` = 15; rollen `it` en `dev`; opmerking hooguit 500 tekens | `kantoor/dashboardkeuze.mjs:12-13`, `kantoor/dashboardkeuze.mjs:57` |

## Klokken in de browser

De module heeft geen achtergrondtaak op de server. Deze klokken lopen in het scherm.

| Wat | Interval | Vindplaats |
|---|---|---|
| Home stil opnieuw tekenen | `5 * 60e3` ms | `portaal/portaal.js:2822-2825` |
| Een sectie stil verversen | `60e3` ms | `portaal/portaal.js:2477-2480` |
| De tijd in de persoonlijke Home | 15000 ms | `portaal/portaal.js:763-766` |
| Het teambord op Team | 30000 ms | `portaal/portaal.js:1458-1463` |
| Wie is waar | 60000 ms | `portaal/portaal.js:1492-1497` |
| AI-werknemers | 5000 ms, na een fout oplopend tot 60000 ms | `portaal/portaal.js:1831-1833`, `portaal/portaal.js:1850` |
| De teller van de knop Volgende | `120e3` ms | `dzt-schil.js:1028` |

## Wat de module op het toestel bewaart

| Sleutel of cache | Waar | Wat | Vindplaats |
|---|---|---|---|
| `dzt-home-skin` | `localStorage` | De gekozen vorm van Home: `oud` of `nieuw` | `portaal/portaal.js:221` |
| `dzt-meldingen-later` | `localStorage` | Tot wanneer de kaart Meldingen verborgen blijft | `portaal/portaal.js:1234`, `portaal/portaal.js:1249` |
| `dzt-volgende` | `sessionStorage` | De laatst bezochte stapel | `dzt-schil.js:1031-1034` |
| `hr-map` | `sessionStorage` | De laatst gekozen map in HR | `portaal/portaal.js:2650` |
| `dzt-portaal-aan`, `dzt-portaal-1` | Cache Storage | De schakelaar en de schil van Home | `portaal/portaal.js:25`, `portaal/portaal.js:40`, `portaal/sw.js:29` |

Het doorstrepen in Kies je dashboard, de weg-rij, Recent geopend in het menu van de persoonlijke Home en het uitgeklapt zijn van Vandaag te doen staan alleen in het geheugen van de pagina (`kies/scherm.js:44`, `portaal/portaal.js:1050-1052`, `portaal/portaal.js:862`, `portaal/portaal.js:218`).
