# Learning: regels en harde grenzen

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Twee sloten op wie wat ziet

- In de code: de poort per route (`learning/routes.mjs:89-102`, `learning/kennis.mjs:357-358`) en de controles per handeling in `POST /api/learning` (`learning/routes.mjs:401-699`).
- In de database: RLS op elke tabel van het schema `learning`, met `learning.ik` en `learning.eigenaar` per transactie (`migraties/961-learning.sql:142-176`; zie [gegevens](gegevens.md)). De batch en de AI-controle schrijven als de persoon zelf of als de eigenaar, zodat de RLS ook daar geldt (`learning/stof.mjs:296-299`, `learning/stof.mjs:375`, `learning/routes.mjs:105-108`).
- Op de host: alleen de paden van Learning op `learning.dztechnologies.dev`, de rol `stagiair` op `app.` alleen Learning en zijn urenweek, het agent-account alleen `GET /api/learningstatus` (`server.mjs:1333`, `server.mjs:1589`, `server.mjs:385`).

## Privacy

- Het reflectie-antwoord en de eigen vragen ziet alleen de persoon zelf, ook de eigenaar niet (RLS `zelf`, `migraties/961-learning.sql:157-159`; `learning/routes.mjs:4-6`). Meekijken en de stand per stagiair lezen ze niet eens (`learning/routes.mjs:192`).
- De vijf kennisvragen zien de leerling, zijn begeleider en de eigenaar (`migraties/1001-learning-vragen.sql:2-3`).
- De antwoordrichting van een losse opdracht en de AI-controle zijn alleen voor de beoordelaars (`learning/extra.mjs:6`, `learning/routes.mjs:67`).
- Naar een model gaat nooit iets van de stagiair bij het maken van lesstof (`learning/stof.mjs:7-8`); bij de controle alleen vraag, richting en antwoord; geen antwoord dat op een wachtwoord lijkt (`learning/extra.mjs:221-232`).
- Geen klantnaam in lesstof, antwoorden, artikelen of bijlagen (`learning/stof.mjs:55-58`, `learning/kennis.mjs:194-196`, `learning/kennis.mjs:302-308`); een zoekvraag van het model noemt nooit een klant, DZT of een teamlid (`learning/stof.mjs:208`).
- Geen geheim, echt IP-adres of MAC-adres in een bijlage (`learning/kennis.mjs:254-298`).
- Log: alleen ids, codes en tellingen (`learning/routes.mjs:108`, `learning/push.mjs:9`, `server.mjs:2109`, `server.mjs:2238`).
- Het systeem maakt nergens accounts aan en zet geen wachtwoorden (`learning/welkom.mjs:9-10`, `scripts/learning.mjs:17`).

## Bon en audit

- `POST /api/learning`, `/api/learningpush` en `/api/learningkennisvraag` staan in `ZONDER_BON`; `POST /api/learning/:id/vraag` ook (`server.mjs:1116`, `server.mjs:1137`). Schrijvende handelingen hebben een eigen sleutel of zijn vanzelf idempotent (`learning/routes.mjs:9-10`).
- `POST /api/learningkennisschrijf`, `/api/learningkennisaanpassen` en `/api/learningkennisbijlage` vallen onder de gewone bon (niet in `ZONDER_BON`, `server.mjs:1116`).
- Audit-acties die de module schrijft: `learning.keurder` (`learning/routes.mjs:558`), `kennis.schrijven` (`learning/kennis.mjs:391`), `kennis.aanpassen` en `kennis.aanpassen.mislukt` (`learning/kennis-aanpassen.mjs:173`, `learning/kennis-aanpassen.mjs:201`), `kennis.bijlage` (`learning/kennis.mjs:494`), `kennis.bijlage.vervallen` (`learning/kennis.mjs:502`), `kennis.export` (`learning/kennis.mjs:452`). Alleen ids, codes en aantallen.

## Idempotentie en sloten

- Inleveren met een sleutel van het toestel (`learning/routes.mjs:493-495`); Vraag erover met de Idempotency-Key als sleutel van de rij (`learning/routes.mjs:355-356`).
- Tellen en schrijven onder een advisory lock per persoon (Vraag erover, bijlagen) of per titel (artikelen) (`learning/routes.mjs:359`, `learning/kennis.mjs:205`, `learning/kennis.mjs:488`).
- De AI-controle schrijft alleen bij dezelfde antwoorden, onder een lock die op de inleverende transactie wacht (`learning/routes.mjs:105-139`).
- De weekronde één keer per vrijdag via `instelling` (`learning/stof.mjs:552-554`); de herinnering één keer per dag via `learning.push_dag` (`learning/push.mjs:47-48`).

## Daglimieten

| Wat | Grens | Vindplaats |
|---|---|---|
| Vraag erover | 30 per persoon per dag | `learning/stof.mjs:473`, `learning/routes.mjs:360-361` |
| Vraag de kennisbank | 30 per persoon per dag | `learning/kennis.mjs:313`, `learning/kennis.mjs:412-413` |
| Artikel schrijven | 30 per persoon per dag | `learning/kennis.mjs:172`, `learning/kennis.mjs:388-389` |
| Aanpassen met AI | 10 per persoon per dag | `learning/kennis-aanpassen.mjs:25`, `learning/kennis-aanpassen.mjs:153-154` |
| Bijlage toevoegen | 30 per persoon per dag | `learning/kennis.mjs:248`, `learning/kennis.mjs:489-490` |

## Wat de module nooit doet

- Een opdracht komt nooit van het model; alleen de begeleidende tekst (`learning/route.mjs:3-5`).
- Groei-gegevens komen nooit in Learning: de code van Learning en de motor importeren `groei/leren.mjs` niet en lezen `personal_groei` niet (bewaakt in `learning/toets.mjs:77-78`). De CEO-route leest via de routes van Groei, zonder kopie (`learning/ceo.mjs:1-5`). Uitzondering in de import: `route.mjs` neemt `DZT_PROFIEL` uit `groei/route.mjs` (`learning/route.mjs:12`) en Aanpassen leest een PDF met `leesBoek` uit `groei/leren.mjs` (`learning/kennis-aanpassen.mjs:160`).
- Weghalen van een artikel of een bijlage bestaat niet; alleen vervallen voor een bijlage (`learning/kennis.mjs:243-244`).
- Niets in Linear of Harvest: het dagplan leest Linear alleen (`learning/dagplan.mjs:8`).
