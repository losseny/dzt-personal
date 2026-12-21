# Werknemers en locatie: regels en grenzen

**Module:** [Werknemers en locatie](werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Ingangen zonder identiteit

- `POST /api/werknemers/sein` en `POST /api/seintje` staan vóór de identiteit en openen alleen met een geldige sleutel in een eigen kop (`server.mjs:1424-1444`). Zonder geldige sleutel of met de schakelaar uit valt het verzoek door naar de gewone stroom (`werknemers/routes.mjs:26`, `locatie/routes.mjs:39`).
- Een sleutel van de verkeerde vorm leidt niet tot een databasevraag (`werknemers/routes.mjs:23`, `locatie/routes.mjs:36`).
- Een sleutel kan alleen een stand zetten: een werkplek alleen de eigen sessies (`werknemers/routes.mjs:38`), een toestel alleen de ene rij van de aanwezigheid (`locatie/routes.mjs:46-58`).
- Sleutels maken en intrekken kan alleen het script als eigenaar; de runtime-rol niet (`migraties/1293-werknemers.sql:55`, `migraties/701-locatie-aanwezig.sql:24`).

## Alleen de eigenaar

- Het bord en de chip zijn alleen voor de eigenaar: `isFitEigenaar` (`fit/routes.mjs:17`) in `werknemers/routes.mjs:93` en `locatie/routes.mjs:21`. Een ander krijgt 404, hetzelfde als een route die niet bestaat.
- Het agent-account krijgt het bord niet (`werknemers/routes.mjs:93`); een lokale identiteit krijgt de chip niet (`locatie/routes.mjs:21`).
- Het belletje en de herinnering gaan alleen naar de eigenaar, nooit per mail (`werknemers/routes.mjs:113`, `locatie/herinnering.mjs:9`).
- Het e-mailadres van de eigenaar staat hard in de code (`server.mjs:316`, `app.js:3124`; niet overgenomen).

## Privacy

- Wat de hook stuurt en de server aanneemt is beperkt tot een vaste lijst velden; een onbekend veld geeft 400. De vraag, de antwoorden, de uitvoer van gereedschap en bestanden gaan nooit mee (`werknemers/hook.mjs:7-8`, `werknemers/kern.mjs:42-46`).
- Het seintje bevat alleen een van vier woorden; een positie of netwerknaam geeft 400 (`locatie/kern.mjs:23-27`).
- Van de locatie wordt alleen de huidige stand bewaard, in één rij die elk seintje overschrijft; geen geschiedenis (`migraties/701-locatie-aanwezig.sql:14`).
- `locatie_toestel` heeft bewust geen tijdstempels (`migraties/701-locatie-aanwezig.sql:7`).
- Geen logregel bij het seintje, de herinnering en het opruimen van de stand; geen eigen statuscode voor de rust (`locatie/routes.mjs:4-6`, `locatie/herinnering.mjs:12`, `locatie/routes.mjs:80`, `push.mjs:103-104`).
- De back-up neemt de tabel `locatie_aanwezig` zonder gegevens mee (`ZONDER_DATA`, `backup.mjs:28`; toets `locatie/toets.mjs:371`).
- `/api/aanwezig` komt niet in de kopie op het toestel (`locatie/scherm.js:6`).
- Een toets controleert dat `locatie/` geen privébronnen noemt en `kantoor/` geen `locatie_` (`locatie/toets.mjs:70-75`).

## Audit en bon

- Het sein en het seintje lopen zonder bon en zonder audit (`werknemers/routes.mjs:6`, `locatie/routes.mjs:5-6`, `server.mjs:1426`, `server.mjs:1440`; toets `werknemers/toets.mjs:147`). Deze module schrijft geen audit-acties.

## Idempotentie en gelijktijdigheid

- Het sein en het seintje lezen hun rij met `FOR UPDATE` in één transactie (`werknemers/routes.mjs:36-48`, `locatie/routes.mjs:51-57`).
- Het belletje: één inbox-regel per wachtbeurt door de sleutel met `wacht_sinds` en `ON CONFLICT DO NOTHING` (`werknemers/routes.mjs:120-122`).
- De herinnering: één per dag door `herinnerd` vóór het versturen (`locatie/herinnering.mjs:46-48`).

## Remmen

- Hooguit 600 seinen per werkplek per uur en 30 seintjes per toestel per uur; beide tellers staan in het geheugen van het proces (`werknemers/kern.mjs:14`, `werknemers/routes.mjs:18`, `locatie/kern.mjs:17`, `locatie/routes.mjs:31`).

## Bewaren

- Sessies en gebeurtenissen 30 dagen ([WNL-12](functionaliteiten/wnl-12-sessies-opruimen-na-30-dagen.md)); de stand van de locatie tot 24 uur na het laatste seintje ([WNL-20](functionaliteiten/wnl-20-de-stand-opruimen.md)).
