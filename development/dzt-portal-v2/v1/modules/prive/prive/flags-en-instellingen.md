# Privé: flags en instellingen

**Module:** [Privé](prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `cc.fit` | Fit 2027: routes, menu, coach en agenda-waarneming | false | `migraties/502-fit.sql:158-159`; `fit/routes.mjs:16` |
| `cc.push.fit-ochtend` | De push van de coach tussen 07:00 en 08:00 | false | `migraties/503-fit-coach.sql:8`; opgebouwd als `cc.push.${categorie}` in `fit/coach.mjs:22` |
| `cc.push.fit-avond` | De push van de coach vanaf 20:30 | false | `migraties/503-fit-coach.sql:9`; `fit/coach.mjs:22` |
| `cc.verbouwing` | Verbouwing: routes (het menu-item staat er altijd, PRV-01) | false | `migraties/602-verbouwing.sql:60-61`; `verbouwing/routes.mjs:15` |
| `cc.groei` | Groei: routes, menu, leesroute van de rapporten | false | `migraties/605-groei.sql:73-74`; `groei/routes.mjs:19` |
| `groei.leren` | Dagelijks leren: routes, batch, Leren vandaag (alleen samen met `cc.groei`) | false | `migraties/607-groei-leren.sql:75-76`; `groei/leren.mjs:28` |
| `groei.rapport` | Het leiderschapsrapport (de taak kijkt niet naar `cc.groei`) | false | `migraties/1010-groei-rapport.sql:22-23`; `groei/rapport.mjs:19`, `groei/rapport.mjs:222` |
| `cc.financien` | Financiën: routes, menu, Je dag, de kwartaalstand voor de board | true | `migraties/941-financien.sql:86-87`; `financien/routes.mjs:21` |

Strategie heeft geen flag. De inventaris noemt `cc.push.fit-ochtend` en `cc.push.fit-avond` "niet gevonden in code"
([inventaris/vlaggen.md](../../../inventaris/vlaggen.md)); de code bouwt de sleutel op uit de categorie (`fit/coach.mjs:22`, `fit/coach.mjs:57`)
en het script Meldingen noemt ze letterlijk (`scripts/meldingen.mjs:17`).

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Fit: trainingen, agendakoppelingen, check-ins per lezing | 200, 500, 100 | `fit/opslag.mjs:68-72` |
| Fit: minuten per training | 1 tot 240 | `fit/kern.mjs:77` |
| Fit: check-in | energie 1-10, slaap 0-24, gewicht 20-400, taille 30-250, notitie 500 | `fit/kern.mjs:95-100` |
| Fit: agendawaarneming verouderd na | 48 uur | `fit/kern.mjs:105` |
| Fit-coach: momenten, stille uren, per dag | 07:00-08:00 en vanaf 20:30; 22:00-07:00; hooguit 2 | `fit/coachkern.mjs:45`, `fit/coachkern.mjs:49`, `fit/coachkern.mjs:53-55` |
| Fit-coach: dezelfde zin niet binnen | 14 dagen | `fit/coachkern.mjs:61` |
| Fit-agenda: venster | gisteren tot 90 dagen vooruit | `fit/coach.mjs:128`, `fit/coach.mjs:133-134` |
| Verbouwing: titel, wie, notitie, naam stap, naam woning | 200, 120, 2000, 80, 120 tekens | `verbouwing/routes.mjs:28-33`, `verbouwing/routes.mjs:92`, `verbouwing/routes.mjs:107` |
| Groei: afvinklijst | hooguit 20 punten van 200 tekens | `groei/routes.mjs:34-36` |
| Groei: tracker | vandaag of tot 7 dagen terug | `groei/routes.mjs:225` |
| Leren: woorden per stuk | `MIN_WOORDEN` 900, `DOEL_WOORDEN` 1700, `MAX_WOORDEN` 2800 | `groei/leren.mjs:31` |
| Leren: vragen per dag, lengte, eerdere | 30, 1000 tekens, 6 | `groei/leren.mjs:285` |
| Leren: eigen boek | hooguit 6 MB; 200 hoofdstukken; 60 s om te lezen | `groei/leren.mjs:672`, `groei/leren.mjs:505`, `groei/leren.mjs:488` |
| Leren: batch | tot 7 werkdagen vooruit; hooguit eens per 20 uur | `groei/leren.mjs:401`, `groei/leren.mjs:469` |
| Rapport: week en maand | zondag 19:00; de 1e 08:00; niet vóór 19 oktober 2026 | `groei/rapport.mjs:20-22` |
| Rapport: lengte | 1200 tot 14000 tekens | `groei/rapport.mjs:24` |
| Financiën: historie, horizon | 24 maanden; 3, 6 of 12 | `financien/kern.mjs:16`, `financien/routes.mjs:100` |
| Financiën: historie-import | hooguit 5000 regels; body 4 200 000 bytes | `financien/routes.mjs:180`, `server.mjs:1621` |
| Financiën: begroting per keer | 1 tot 200 regels | `financien/routes.mjs:140` |
| Strategie: zoeken, lijst | 100 tekens, 200 vragen | `strategie/routes.mjs:32`, `strategie/routes.mjs:38` |

## Instellingen buiten de database

- De zinnenbibliotheek van de Fit-coach staat in een bestand buiten git onder `LOCALAPPDATA` (`fit/coach.mjs:25-26`).
- Het pad naar Python voor eigen boeken: `UREN_PYTHON`, anders een vast pad (`groei/leren.mjs:34`).
- Het rapport leest een bestand op een vast pad buiten de repo (`groei/rapport.mjs:23`).
- `UREN_PG` zet het model uit onder toets (`groei/leren.mjs:234`, `groei/rapport.mjs:194`).

## Op het toestel

Niets: de module bewaart niets op het toestel; Financiën en Leren vandaag blijven expres buiten de lokale kopie (`financien/scherm.js:5`,
`app.js:9664`).
