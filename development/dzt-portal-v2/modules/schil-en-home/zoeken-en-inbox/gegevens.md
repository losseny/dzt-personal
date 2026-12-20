# Zoeken en inbox: gegevens

**Module:** [Zoeken en inbox](zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Eigen tabellen

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `inbox` | Per persoon één regel per gebeurtenis: `gebruiker_id`, `soort`, `titel`, `door`, `app`, `pad`, `sleutel`, `gemaakt`, `gelezen`, `weg` | `migraties/1080-inbox.sql:5-18`; `weg` in `migraties/1195-inbox-weg.sql:4` | Gelezen en gewijzigd door `inbox/routes.mjs:16-30`, `47`, `52`, `58-59`, `65-66`; geschreven door `inbox_meld` (`migraties/1222-mijn-gesprek.sql:19-23`) en door andere modules, zie [koppelingen](koppelingen.md) |
| `eigen_todo` | Per persoon een todo: `gebruiker_id`, `tekst`, `deadline`, `af_op`, `gemaakt` | `migraties/1130-eigen-todo.sql:4-11` | `eigentodo/routes.mjs:23`, `28`, `37-38`, `43`, `49`, `67` |

Zoeken heeft geen eigen tabel: er is bewust geen indextabel (`zoek/zoek.mjs:5-7`). Wel eigen indexen en één functie:

| Onderdeel | Wat het is | Gemaakt in |
|---|---|---|
| `zoek_klant`, `zoek_project`, `zoek_projectstap`, `zoek_werkitem`, `zoek_notitie`, `zoek_dossier_item`, `zoek_offerte`, `zoek_factuur`, `zoek_mail_threads`, `zoek_mail_messages`, `zoek_mail_drafts`, `zoek_kennis_item`, `zoek_klant_document` | GIN-indexen op een expressie, één per doorzochte tabel | `migraties/1058-zoeken.sql:6-18`; opnieuw gemaakt in `migraties/1060-zoeken-accenten.sql:8-33`; `zoek_mail_messages` opnieuw in `migraties/1356-mail-zoeken-hele-tekst.sql:3-4` |
| `zoek_unaccent(text)` | `IMMUTABLE` functie om de extensie `unaccent` | `migraties/1060-zoeken-accenten.sql:5-7` |
| `inbox_wie`, `inbox_zichtbaar` | Indexen op `inbox` per gebruiker, nieuwste eerst; de tweede alleen voor regels die niet weg zijn | `migraties/1080-inbox.sql:18`, `migraties/1195-inbox-weg.sql:5` |
| `eigen_todo_wie` | Index op `eigen_todo (gebruiker_id, af_op)` | `migraties/1130-eigen-todo.sql:12` |

## Databasefuncties en triggers van de inbox

| Functie | Wat hij doet | Geldende versie |
|---|---|---|
| `inbox_ik()` | Het id van wie de wijziging doet, uit de instelling `dzt.ik` | `migraties/1080-inbox.sql:21` |
| `inbox_naam(g)` | De naam van een gebruiker | `migraties/1080-inbox.sql:22` |
| `inbox_meld(g, s, t, d, a, p, k)` | Eén melding vastleggen | `migraties/1222-mijn-gesprek.sql:19-23` |
| `inbox_genoemd(tekst)` | Wie er met @voornaam wordt genoemd | `migraties/1224-noemen-begin.sql:5-11` |
| `inbox_leider(pid)`, `inbox_vandaag()` | De leider van een niet-afgerond project; de datum in Europe/Amsterdam | `migraties/1105-inbox-breed.sql:75-76` |
| `inbox_fases_laat()` | Meldingen voor fases over de streefdatum | `migraties/1105-inbox-breed.sql:113-118` |
| `werkitem_inbox` (trigger op `werkitem`) | Item op iemands naam | `migraties/1080-inbox.sql:38-47` |
| `projectstap_inbox` (trigger op `projectstap`) | Projecttaak op iemands naam | `migraties/1254-inbox-taak-open.sql:5-12` |
| `werkbericht_inbox` (trigger op `werkbericht`) | Opmerking of portaalbericht bij een item | `migraties/1222-mijn-gesprek.sql:26-46` |
| `projectstap_opmerking_inbox` (trigger op `projectstap_opmerking`) | Opmerking bij een projecttaak | `migraties/1254-inbox-taak-open.sql:20-31` |
| `uur_week_inbox` (trigger op `uur_week`) | Week goedgekeurd of teruggestuurd | `migraties/1201-uren-opmerking.sql:5-12` |
| `learning.inlevering_inbox`, `learning.extra_inbox`, `learning.nieuws_inbox` | Opdrachten en nieuws van Learning | `migraties/1105-inbox-breed.sql:34-70` |
| `projectstap_wacht_inbox`, `werkitem_wacht_inbox`, `werkrelatie_inbox` | Op Wacht en geblokkeerd | `migraties/1254-inbox-taak-open.sql:14-18`, `migraties/1105-inbox-breed.sql:86-108` |

## Tabellen van andere modules die deze module leest of schrijft

| Tabel | Gebruik | Vindplaats |
|---|---|---|
| `klant`, `project`, `projectstap`, `werkitem`, `gebruiker`, `notitie`, `dossier_item`, `offerte`, `factuur`, `mail_threads`, `mail_messages`, `mailbox_grants`, `app_users`, `mail_weging`, `mail_drafts`, `kennis_item`, `klant_document` | Gelezen door zoeken | `zoek/zoek.mjs:79-165` |
| `feature_flag` | Gelezen: `werk`, `learning`, `learning.kennis` | `zoek/zoek.mjs:171`, `eigentodo/routes.mjs:30`, `eigentodo/routes.mjs:55`, `hulp.mjs:33` |
| `projectstap`, `projectstap_opmerking`, `werkitem`, `werkbericht` | Gelezen door `GET /api/inbox` voor de status en de deadline | `inbox/routes.mjs:22-27` |
| `project` | Gelezen en `row_version` verhoogd bij een todo naar een project | `eigentodo/routes.mjs:59`, `eigentodo/routes.mjs:66` |
| `projectstap` | Een rij erbij bij een todo naar een project | `eigentodo/routes.mjs:62-65` |
| `audit_event` | De actie `eigentodo.project` | `eigentodo/routes.mjs:68`, `eigentodo/toets.mjs:68` |
| `command_receipt` | Het antwoord van een mutatie op `/api/eigentodo` bij de `Idempotency-Key`; niet voor `/api/inbox` | `server.mjs:1116`, `server.mjs:1155-1166` |
| `uur_week`, `learning.inlevering`, `learning.stuk`, `learning.profiel`, `learning.extra`, `learning.nieuws`, `werkrelatie`, `projectfase` | Gelezen door de triggers en de ronde van de inbox | `migraties/1105-inbox-breed.sql:17-118` |

## Eenheden en vaste afspraken

- Een regel in de inbox is uniek per ontvanger en `sleutel` (`migraties/1080-inbox.sql:16`). De sleutel begint met een woord voor de soort gebeurtenis en bevat het id, met dubbele punten ertussen, bijvoorbeeld `werkitem:<id>:<ontvanger>` (`migraties/1080-inbox.sql:43`). `GET /api/inbox` leest de eerste twee delen terug (`inbox/routes.mjs:16`).
- `pad` is het deel na het adres, altijd met een hekje vooraan (`migraties/1105-inbox-breed.sql:13`); `app` zegt in welke schil het opent (`inbox/inbox.js:16`, `inbox/inbox.js:124`).
- `gelezen` en `weg` zijn tijdstippen; leeg betekent ongelezen of niet weg (`migraties/1080-inbox.sql:15`, `migraties/1195-inbox-weg.sql:4`).
- Het id van `inbox` is een `bigserial`; de routes nemen het aan als tekst van cijfers (`inbox/routes.mjs:63`).
- De stempel van Alles weg is een tijdstip in UTC met microseconden, als tekst (`inbox/routes.mjs:47`, `inbox/routes.mjs:51`).
- De deadline van een todo is een datum JJJJ-MM-DD; `af_op` is een tijdstip (`eigentodo/routes.mjs:10`, `migraties/1130-eigen-todo.sql:8-9`). "Vandaag" is gerekend in Europe/Amsterdam (`eigentodo/routes.mjs:28`).
- De rol `dzt_uren` krijgt lezen en schrijven op `inbox` en `eigen_todo` als die rol bestaat (`migraties/1080-inbox.sql:94-98`, `migraties/1130-eigen-todo.sql:14-17`).
- `inbox` heeft een strakkere instelling voor autovacuum (`migraties/1650-autovacuum-drukke-tabellen.sql:13`).
