# Vandaag en dag: regels en grenzen

**Module:** [Vandaag en dag](vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wie

- Bijna alles is alleen van de eigenaar: `cc.eigenaar` en het e-mailadres gelijk aan `EIGENAAR`. Open geeft dan 403 (`vandaag/open.mjs:640`); de andere routes 404 (`vandaag/todo.mjs:84`, `vandaag/doorzet.mjs:98`, `dag/routes.mjs:384`, `dag/routes.mjs:434`, `dag/routes.mjs:477` en elke route in `dag/routes.mjs:614-1153`).
- Uitzondering: de takenlijst is voor iedereen met `werk.gebruiken` of `werk.eigen`, niet voor het agent-account (`vandaag/takenlijst.mjs:46`).
- Het agent-account (MCP) mag `GET /api/moment`, `/api/dag`, `/api/open` en `/api/todo` en `POST /api/todo` (`server.mjs:380`); het krijgt de Signalen van DZT Regels niet (`vandaag/open.mjs:679-686`) en geen privé-titels (`dag/routes.mjs:955`). Klaargezet weigert het agent-account (`klaargezet.mjs:26`).

## Privé

- Privé en privé-sport vallen weg uit Open, Je dag, het dagplan en de voorstellen (`vandaag/dag.mjs:34`, `vandaag/open.mjs:604-605`, `vandaag/open.mjs:298-309`).
- Reisinformatie is privé: alleen op het eigen scherm, nooit naar een model, het team of een log (`dag/reis.mjs:4-5`, `dag/routes.mjs:724-729`).
- Een titel van privé, sport of de avond komt nooit mee in het moment of het plan; alleen via `GET /api/dagtitels` met de eigen Access-inlog (`vandaag/moment.mjs:11`, `dag/routes.mjs:953-955`).
- De vertrekmelding en de bundels noemen nooit een titel, naam of plek (`meldingen/bundel.mjs:12-13`, `migraties/513-push-vertrek.sql:6-7`).
- Een positie wordt nooit bewaard, gelogd of aan een model gegeven (`dag/routes.mjs:994-996`, `dag/routes.mjs:1023-1024`).

## Nooit versturen of zelf wijzigen

- Doorzetten en de voorbereiding maken alleen een concept; versturen doet de eigenaar (`vandaag/doorzet.mjs:3-4`, `dag/routes.mjs:1147-1151`).
- Facturen op Open worden alleen getoond (`vandaag/open.mjs:371`).
- Rust en Laat veranderen niets in Gmail, Notion of het ticket (`vandaag/open.mjs:710-712`, `migraties/207-open.sql:2`).
- Een todo wordt alleen op de klik of het woord van de eigenaar gewijzigd, met vers lezen en teruglezen (`vandaag/todo.mjs:110-115`).

## Eerlijk over wat niet gelezen is

- Een bron die faalt, is `null` of staat in `niet`, nooit 0 of leeg (`vandaag/open.mjs:414-419`, `vandaag/dag.mjs:10`, `dag/routes.mjs:869-870`, `vandaag/overzicht.mjs:51`).

## Eén keer, ook bij een dubbele klik of herhaling

- Doorzetten: één ticket per zaak per dag via de markering (`vandaag/doorzet.mjs:106`).
- Todo uit het gesprek: dezelfde markering geeft dezelfde todo (`vandaag/todo.mjs:132-133`).
- Voorbereidingsnotitie: een vaste uuid per meeting (`dag/routes.mjs:607-608`).
- Pushmeldingen: eerst `bezig` vastleggen, dan sturen; `onbekend` wordt nooit opnieuw geprobeerd (`meldingen/bundel.mjs:20`, `meldingen/bundel.mjs:216`, `meldingen/bundel.mjs:270-271`).
- Potlood: een vaste id uit de markering (`agenda.mjs:141-147`).

## Grenzen naar buiten

- Google Routes: hooguit 200 vragen per dag over alle onderdelen, 10 achter de hand voor de vertrekmelding (`dag/routes.mjs:58-60`).
- Nominatim hooguit één vraag per 1,1 s; MET Norway en OSM met een eigen User-Agent (`dag/routes.mjs:51`, `dag/routes.mjs:175`, `dag/routes.mjs:191`).
- De kern hooguit 40 modelvragen per dag (`vandaag/open.mjs:638`).
- Urgent hooguit 5 meldingen per dag (`meldingen/bundel.mjs:29`).

## Audit

| Actie | Waar |
|---|---|
| `open.rust`, `open.rust_uit`, `open.laat` | `vandaag/open.mjs:719`, `vandaag/open.mjs:735`, `vandaag/open.mjs:743` |
| `doorzet.ticket` | `vandaag/doorzet.mjs:115`, `vandaag/doorzet.mjs:122` |
| `todo.nieuw`, `todo.gesprek`, `todo.zet`, `todo.klaar`, `todo.weg`, `todo.terug`, `todo.ongedaan` | `vandaag/todo.mjs:129`, `vandaag/todo.mjs:153`, `vandaag/todo.mjs:178`, `vandaag/todo.mjs:199` |

`POST /api/onderweg`, `/api/afstand` en `/api/naarhuis` krijgen geen bon en geen audit (`server.mjs:1116`).

## Staat in het geheugen van het proces

Na een herstart weg: de lijst Open (`vandaag/open.mjs:641`), de kernen die niet bewaard zijn (`vandaag/open.mjs:642`), de feiten van wie het doet (`vandaag/wie.mjs:242`), de geheugens per bron (`dag/routes.mjs:176`), de plaatsen (`dag/routes.mjs:180`), de Routes-teller (`dag/routes.mjs:231`), de laatste check (`dag/routes.mjs:274`), het laatste vertrek, het ritdoel en naar huis (`dag/routes.mjs:352`, `dag/routes.mjs:356`), de tegels (`dag/routes.mjs:355`), de meetingkeuzes (`dag/routes.mjs:549`), de cache van de todo's (`vandaag/todo.mjs:55`) en de deelnemerslijsten (`dag/lijst.mjs:7-9`).
