# Regels en ketens: gegevens

**Module:** [Regels en ketens](regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Eigen tabellen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `regel_treffer` | Per regel en per ding dat de regel ving: `regel`, `sleutel`, de rij-id `id`, `titel`, `zin`, `link`, `urgent`, `stand` (`open`, `weg`, `dicht`, `schaduw`), `keer`, `eerst_op`, `laatst_op`, `dicht_op`. Sleutel `(regel, sleutel)` | `migraties/1042-regels.sql:5-20`; CHECK op `link` vervangen in `migraties/1640-regel-link-https.sql:5-7` | geschreven door `regels/routes.mjs:75-90`, `regels/routes.mjs:119`; gelezen door `regels/routes.mjs:91`, `regels/routes.mjs:97-98`, `regels/routes.mjs:108-110` |
| `keten_mail` | Welk gesprek in DZT Mail bij welke keten hoort: `thread_id`, `keten_id` (32 hex), `gemaakt`, `gekoppeld_door`, `op` | `migraties/302-keten-mail.sql:4-11` | geschreven door `ketens/routes.mjs:93`; gelezen door `ketens/routes.mjs:86-87` en door DZT Mail en het Kantoor ([inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md), regel 123) |

## Tabellen van andere modules die deze module gebruikt

| Tabel | Wat de module ermee doet | Gemaakt in (migratie) | Vindplaats |
|---|---|---|---|
| `crm_pagina` | De pagina's van de ketens-database (bron = de ketens-database) in de vorm van Notion: lezen, bijwerken van `props`, nieuwe pagina, import | `migraties/1216-crm.sql:8-17` | `ketens/ketens-db.mjs:39`, `ketens/ketens-db.mjs:47`, `ketens/ketens-db.mjs:51`, `ketens/ketens-db.mjs:56`, `ketens/ketens-db.mjs:70` |
| `notion_archief` | Bron van de import | `migraties/1211-notion-archief.sql:6` | `ketens/ketens-db.mjs:66` |
| `feature_flag` | De flags van [flags en instellingen](flags-en-instellingen.md); de overstap en het script schrijven erin | `006-koppelingen-en-flags.sql` | `ketens/ketens-db.mjs:84`, `scripts/ketens.mjs:22`; lezen via `vlag` (`hulp.mjs`) |
| `audit_event` | De audit-acties van [regels en grenzen](regels-en-grenzen.md); de schaduw leest of er vandaag al een audit was | `004-audit-en-idempotentie.sql` | `ketens/mailsync.mjs:202`, `scripts/ketens.mjs:37` |
| `push_toestel`, `app_users`, `gebruiker` | De toestellen van de eigenaar (RGL-05); het team van Plan dit | `117-push-vraag.sql`, `101-mail-basis.sql`, `001-basis.sql` | `regels/routes.mjs:22-23`, `ketens/plan.mjs:14-15` |
| `care_contract`, `klant` | Contracten die aflopen; momenten van de Care-reis | `023-care-contracten.sql`, `001-basis.sql` | `regels/routes.mjs:25-27`, `regels/routes.mjs:31-38` |
| `care_moment`, `care_rapport` | Open momenten van de Care-reis en de stand van het Care-rapport | `1134-care-reis.sql`, `1221-care-rapport.sql` | `regels/routes.mjs:31-34` |
| `project`, `offerte` | Care-project met akkoord zonder contract; offerte bij een todo | `001-basis.sql` | `regels/routes.mjs:36-38`, `ketens/mailsync.mjs:44-45` |
| `pakbon` | Getekende pakbonnen van de laatste 60 dagen | `1301-pakbon.sql` | `regels/routes.mjs:41-42` |
| `inkoopfactuur` | Open facturen met een vervaldatum | `1059-inkoopfactuur.sql` | `regels/routes.mjs:45-46` |
| `mail_threads`, `mail_messages` | Gesprek en berichten voor Pak op, Plan dit en de rondes | `101-mail-basis.sql` | `ketens/routes.mjs:86`, `ketens/plan.mjs:41-50`, `ketens/mailsync.mjs:97-108`, `ketens/mailsync.mjs:189-197` |
| `mail_weging` | Privé, taak en soort van een gesprek | `113-mail-weging.sql` | `ketens/routes.mjs:86-87`, `ketens/mailsync.mjs:47`, `ketens/mailsync.mjs:190` |
| `mail_actie`, `mail_actie_beleid` | Salesgesprek en het beleid `offertetodo` bij het sluiten van todo's | `118-mail-acties.sql` | `ketens/mailsync.mjs:43-46` |

De migraties van de tabellen van andere modules komen uit `inventaris/tabellen/tabellen.md` en zijn niet allemaal geopend.

Niet gebruikt door de bestanden van deze module, wel in een migratie met de naam ketens: `kantoor_recht` (`migraties/301-ketens.sql:4-10`); de tabel hoort bij het Kantoor ([inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md), regel 115).

## Eenheden en vaste afspraken

- Id's van ketens en stappen: 32 tekens hex zonder streepjes (`ketens/kern.mjs:11`, `ketens/schrijf.mjs:15`); in `crm_pagina` als uuid met streepjes (`ketens/ketens-db.mjs:17`).
- Datums: `JJJJ-MM-DD` in de tijdzone Europe/Amsterdam (`ketens/routes.mjs:9`, `regels/routes.mjs:18`).
- De velden van een keten of stap zijn de Notion-velden: Naam, Type (Keten, Stap), Status (Open, Huidige stap, Wacht, Te bevestigen, Klaar, Gepauzeerd), Domein (DZT, Privé), Stapnr, Kind (do, draft, wait), Laag, Eigenaar, Deadline, Checkdatum, Laatste beweging, Volgende actie, Gmail Thread ID, Afgevinkt, Hoort bij, Project (`ketens/kern.mjs:14-25`, `ketens/schrijf.mjs:17-20`, `ketens/schrijf.mjs:138-140`).
- Duur bij Plan dit in minuten (`ketens/plan.mjs:11`).
