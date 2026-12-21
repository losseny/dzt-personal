# Verlof: regels en grenzen

**Module:** [Verlof](verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Altijd

- **Eén transactie met bon.** Elke POST draait in één transactie met een Idempotency-Key; zonder sleutel 428 (`server.mjs:6`, `server.mjs:1133-1141`). Het scherm stuurt een sleutel per venster of per actie (`urenapp/urenapp.js:1543`, `urenapp/urenapp.js:1547`).
- **Beslissen met slot en versie.** `POST /api/verlof/:id` zet de rij vast met `FOR UPDATE` en eist de juiste `row_version` (`verlof/routes.mjs:224-227`); alleen `aangevraagd` is nog te veranderen (`verlof/routes.mjs:228`).
- **Alleen de eigenaar beslist.** Goedkeuren en afwijzen alleen door de eigenaar; intrekken alleen door de aanvrager; anders 404 (`verlof/routes.mjs:229-230`).
- **Alleen zichzelf.** Een medewerker leest en wijzigt alleen zijn eigen rijen (`verlof/routes.mjs:176`, `verlof/routes.mjs:183`, `verlof/routes.mjs:226`); `?wie=` is alleen voor de eigenaar (`verlof/routes.mjs:179`).
- **Uit = niet bestaan.** Zonder de vlaggen geeft `GET` `{ aan: false }` en een `POST` 404 (`verlof/routes.mjs:173`, `verlof/routes.mjs:198`, `verlof/routes.mjs:221`).
- **Onbekende velden geweigerd.** Een aanvraag met een ander veld geeft 400 (`verlof/routes.mjs:92-93`).
- **Werkdagen.** Vakantie telt alleen maandag tot en met vrijdag zonder Nederlandse feestdag (`verlof/routes.mjs:28`, `mail/planblok.mjs:70-73`).
- **Overwerk na vijf uur.** De eerste 300 minuten boven het contract per week tellen niet (`verlof/routes.mjs:22`, `verlof/routes.mjs:87`); een opgave mag niet hoger zijn dan wat de uren zeggen (`verlof/routes.mjs:207`).
- **Eén lopende opgave overwerk per week** (unieke index, `migraties/1550-verlof.sql:41`; 409 in de route, `verlof/routes.mjs:205`).
- **Saldo gekeurd bij aanvragen en goedkeuren** (`verlof/routes.mjs:209-211`, `verlof/routes.mjs:231-234`).

## Nooit

- **Nooit wissen.** De rol `dzt_uren` heeft geen DELETE op `verlof` (`migraties/1550-verlof.sql:60`).
- **Nooit de notitie in het belletje, de audit of de dagkaart.** `omschrijving` heeft geen notitie (`verlof/routes.mjs:127-133`); de audit alleen de soort of stand (`verlof/routes.mjs:215`, `verlof/routes.mjs:237`); `verlofDagen` geeft geen notitie (`verlof/routes.mjs:45`).
- **Nooit een reden in Wie is waar.** `metVerlof` geeft alleen id's (`verlof/routes.mjs:248-249`).
- **Niets naar buiten.** Geen mail, geen externe partij; zo staat het in het commentaar (`verlof/routes.mjs:2-3`, `migraties/1550-verlof.sql:8`) en in de code van de module is geen uitgang gevonden `[gecontroleerd]`.
- **Geen ziekte.** De soorten zijn `vakantie`, `vrij` en `overwerk` (`verlof/routes.mjs:23`, `migraties/1550-verlof.sql:21`).
- **Geen AI.** Alles is een regel (`verlof/routes.mjs:2-3`).

## Audit-acties

| Actie | Details | Vindplaats |
|---|---|---|
| `verlof.aanvraag` | `{ soort }` | `verlof/routes.mjs:215` |
| `verlof.goedkeuren`, `verlof.afwijzen`, `verlof.intrekken` | `{ status }` | `verlof/routes.mjs:237` |

## Database

CHECK-regels per soort (`migraties/1550-verlof.sql:34-37`): vakantie met `tot` hooguit 60 dagen na `van`, `deel`, `dag_min` en zonder `duur_min` of saldo, een halve dag op één dag; vrij zonder `tot` en `deel`, met `duur_min` hooguit 1440; overwerk zonder `tot`, `deel` of saldo, `van` op een maandag. `duur_min` tussen 1 en 3600, `dag_min` tussen 1 en 1440, notitie hooguit 500 tekens (`migraties/1550-verlof.sql:25-28`).
