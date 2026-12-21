# Uren: gegevens

**Module:** [Uren](uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `uur` | Eén urenregel: medewerker, project, taak, datum, `duur_min`, notitie, `factureerbaar`, `kwalificatie`, `vergrendeld`, `factuur`, `row_version`, `correctie_van`, `timer_sec`, `kosttarief_cent`, `verkooptarief_cent`, `bron`, `reis_van`, Harvest-velden | `migraties/001-basis.sql:57`; kolommen in `migraties/002-geld-en-minuten.sql:5-9`, `migraties/004-audit-en-idempotentie.sql:29`, `migraties/009-uren-week.sql:25-38`, `migraties/009-uren-week.sql:66`, `migraties/029-uren-assistent.sql:5`, `migraties/1111-uren-mcp.sql:4-5`, `migraties/1153-uur-bron-agenda.sql:5-6`, `migraties/1185-reisrij.sql:11` | geschreven door `server.mjs`, `uren.mjs`, `urenimport.mjs`, `urenapp/routes.mjs`; gelezen door die en door `urenapp/herinnering.mjs` |
| `uur_week` | Weekstatus per medewerker: status, ingediende regel-id's, totaal, wie indiende en beoordeelde, reden of opmerking | `migraties/009-uren-week.sql:7` | `uren.mjs`, `server.mjs` |
| `timer` | De lopende timer per medewerker, met `plek` en `werkitem_id` | `migraties/009-uren-week.sql:39`; `migraties/998-uren-herinnering.sql:18`; `1020-werk.sql` (kolom `werkitem_id`) | `uren.mjs`, `urenapp/routes.mjs` |
| `tarief` | Kost- en verkooptarieven in centen per uur met ingangsdatum | `migraties/009-uren-week.sql:50` | `uren.mjs` |
| `agenda_auto_run` | Welke dagen de agenda-automaat per medewerker deed, met tellingen | `migraties/010-agenda-per-persoon.sql:6` | `uren.mjs` |
| `uur_assistent` | Per medewerker en voorstel het antwoord `auto` of `nee` en het uur dat eruit kwam | `migraties/029-uren-assistent.sql:7` | `uren.mjs`, `urenapp/routes.mjs` |
| `projectstap_uur` | Koppeling uur aan projecttaak | `migraties/1520-uren-per-taak.sql:6` | `uren.mjs`, `server.mjs`, `urenapp/routes.mjs` |
| `werk_uur` | Koppeling uur aan ticket of werkitem | `migraties/1020-werk.sql:91` | `uren.mjs`, `urenapp/routes.mjs` |
| `uren_herinnering_dag` | Per medewerker en dag de stand van de herinnering | `migraties/998-uren-herinnering.sql:8` | `urenapp/herinnering.mjs` |
| `plek` | Naam en adres van een plek voor de routeberekening | `migraties/1185-reisrij.sql:16` | `urenapp/routes.mjs` (schrijven) |
| `app_feedback` | Feedback per module uit de eerste versie van de Uren-app | `migraties/996-urenapp.sql:8` | niet gelezen of geschreven door de gelezen code; `urenapp/routes.mjs:271-273` leest `feedback` |
| `rit` | Ritten; de Uren-app schrijft de rit bij een uur en de kolommen `reis` en `doel` | `migraties/016-ritten.sql:4`; `migraties/1185-reisrij.sql:7`; `migraties/1187-rit-doel.sql:5` | `urenapp/routes.mjs`, `server.mjs:728` (module Ritten is eigenaar) |
| `push_toestel`, `app_users` | Toestellen voor push, met de kolom `uren` | `migraties/117-push-vraag.sql:3`, `migraties/101-mail-basis.sql:1`; `migraties/998-uren-herinnering.sql:6` | `urenapp/routes.mjs`, `urenapp/herinnering.mjs` |
| `feature_flag` | De vlaggen van [flags en instellingen](flags-en-instellingen.md) | `migraties/006-koppelingen-en-flags.sql:3` | via `vlag` (`hulp.mjs:33`) |
| `audit_event`, `command_receipt` | Audit en de bon per Idempotency-Key | `migraties/004-audit-en-idempotentie.sql:3`, `migraties/004-audit-en-idempotentie.sql:21` | via `audit` en `muteer` (`server.mjs:1134-1169`) |
| `gebruiker`, `rol_permissie`, `gebruiker_uit` | Accounts met `uren_week` en `agenda_auto`, rechten per rol, modules uit per persoon | `migraties/001-basis.sql:5`, `migraties/003-identiteit-en-rechten.sql:7`, `migraties/018-toegang-per-persoon.sql:4` | gelezen door `uren.mjs`, `urenimport.mjs`, `urenapp/routes.mjs` |
| `klant`, `project`, `taak`, `project_taak` | Stamdata | `migraties/001-basis.sql:16`, `migraties/001-basis.sql:35`, `migraties/001-basis.sql:26`, `migraties/001-basis.sql:47` | alleen gelezen |
| `projectstap`, `werkitem`, `werk_alias` | Projecttaken en tickets | `migraties/1046-projectsoort.sql:10`, `migraties/1020-werk.sql:32`, `migraties/1020-werk.sql:85` | alleen gelezen |
| `factuur_regel` | Of een uur op een factuur staat | `migraties/011-facturen.sql:52` | gelezen in `uren.mjs:865` |
| `notitie` | Voorbereidingsnotitie bij een afspraak | `migraties/020-notities.sql:5` | gelezen in `uren.mjs:943` |
| `verlof` | Goedgekeurde vakantiedag | `migraties/1550-verlof.sql:18` | gelezen in `urenapp/herinnering.mjs:26` |
| `mail_messages`, `mailboxes`, `mailbox_grants`, `mail_weging` | Uitgaande mail voor werk zonder tijd | `migraties/101-mail-basis.sql:31`, `migraties/101-mail-basis.sql:5`, `migraties/101-mail-basis.sql:11`, `migraties/113-mail-weging.sql:3` | gelezen in `uren.mjs:652-656` |
| `feedback` | Meldingen van het team | `migraties/1062-feedback.sql:6` | gelezen in `urenapp/routes.mjs:271-273` |
| `rit_tarief` | Tarief per km | `migraties/016-ritten.sql:30` | gelezen via `TARIEF_OP` (`ritten.mjs:144`) in `urenapp/routes.mjs:231` |

Functies in de database die de module aanroept: `learning.op_stage` en `learning.urenkeurder` (`uren.mjs:775`; `migraties/992-stage-keurder.sql:3`, `migraties/991-stagiair-uren.sql:16`), `learning.dagplan_af` (`uren.mjs:629`; `migraties/995-dagplan.sql:36`), `uur_slot` (`migraties/001-basis.sql:78`), `uur_week_inbox` (`migraties/1105-inbox-breed.sql:17`, `migraties/1201-uren-opmerking.sql:5`).

Eenheden en vaste afspraken:

- Tijd in hele minuten (`duur_min`), 1 tot 1440 per regel; een correctieregel mag negatief zijn, van -1440 tot 1440 en niet 0 (`migraties/009-uren-week.sql:34-35`).
- Geld in hele centen; tarieven gaan als tekst over JSON (`uren.mjs:916`, `uren.mjs:924`, `server.mjs:573`).
- Km in hectometers (`km_hm`) (`urenapp/routes.mjs:320`, `urenapp/urenapp.js:84`, `urenapp/urenapp.js:87`).
- Een week is de maandag als datum (`uren.mjs:20-24`, `migraties/009-uren-week.sql:9`).
- De dag is de kalenderdag in `Europe/Amsterdam` (`uren.mjs:27`, `urenapp/herinnering.mjs:21`, `urenapp/urenapp.js:89`).
- `kwalificatie` is `factureerbaar`, `inbegrepen` of `intern`; `factureerbaar` volgt de kwalificatie (`migraties/009-uren-week.sql:28`).
- `bron` is leeg, `assistent`, `claude` of `agenda-automatisch` (`migraties/1153-uur-bron-agenda.sql:6`).
- De herkomst van een voorstel staat achter in de notitie als `— uit agenda`, `— uit mail`, `— uit Linear` of `— uit dagplan` (`uren.mjs:545`, `uren.mjs:605`, `uren.mjs:642`, `uren.mjs:676-678`).
- Een van–tot staat vooraan in de notitie als `uu:mm–uu:mm` (`urenapp/logica.js:193-203`).
- De rit van een uur heeft `agenda_id = 'uur:<id>'` (`urenapp/routes.mjs:35`).
