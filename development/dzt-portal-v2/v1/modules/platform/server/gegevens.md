# Server: gegevens

**Module:** [server](server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De server heeft weinig eigen tabellen. Hieronder staan de tabellen die `server.mjs`, `hulp.mjs` en `db.mjs` zelf lezen of schrijven. Het datamodel als geheel hoort bij module datamodel.

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `command_receipt` | De bon van een wijzigend verzoek: `sleutel` (uuid), `actor_id`, `verzoek_hash` (64 hextekens), `antwoord` (jsonb), `tijd` | `migraties/004-audit-en-idempotentie.sql:21` | geschreven en gelezen door `muteer` (`server.mjs:1155-1166`); gewist na 90 dagen door `achtergrond.mjs:271` |
| `audit_event` | Het auditlog: `actor_id`, `actie`, `object_type`, `object_id`, `details`, `tijd`; alleen toevoegen (trigger) | `migraties/004-audit-en-idempotentie.sql:3-18` | geschreven via `audit` (`hulp.mjs:18`); gelezen door `GET /api/audit` (`server.mjs:748`) |
| `schema_migratie` | Welke migraties zijn toegepast: `nr`, `naam`, `hash`, `toegepast_op` | gemaakt door `migreer` zelf (`db.mjs:95-96`), niet door een migratie | `db.mjs:77-80`, `db.mjs:97-114` |
| `feature_flag` | De schakelaars: `sleutel`, `aan`, `toelichting` | `migraties/006-koppelingen-en-flags.sql:3` | gelezen via `vlag` (`hulp.mjs:33`) en door `GET /api/schakelaars` (`server.mjs:682`) |
| `gebruiker` | De accounts: e-mail, naam, rol, actief, normuren, de koppelingen met Access en Google | `001-basis.sql` (kolommen in latere migraties, niet nagelopen) | `gebruiker()` (`server.mjs:492-516`), accounts beheren (`server.mjs:756-826`), `lijsten` (`server.mjs:534`), het opstartblok (`server.mjs:1705`) |
| `rol_permissie` | Welke permissie bij welke rol hoort | `003-identiteit-en-rechten.sql` | gelezen door `gebruiker()` (`server.mjs:520`) en `lijsten` (`server.mjs:536`) |
| `gebruiker_uit` | Per persoon de modules die uit staan, met wie het zette | `migraties/018-toegang-per-persoon.sql:4` | gelezen in `server.mjs:521`, `server.mjs:537`; geschreven in `server.mjs:793-794` |
| `sessie` | Sessies van de eigen login | `401-google-login.sql` | geteld in `server.mjs:535`; gewist in `server.mjs:783`, `server.mjs:804` (module identiteit is eigenaar) |
| `klant`, `project`, `taak`, `project_taak` | Stamdata | `001-basis.sql` | gelezen door `lijsten` (`server.mjs:529-532`); geschreven door de stamdataroutes (`server.mjs:835-916`); `klant` gelezen door `klantInTekst` (`hulp.mjs:28`) |
| `uur`, `uur_week`, `rit`, `projectstap_uur` | Uren en wat eraan hangt | zie de module Uren | de urenroutes in `server.mjs:564-743` (SRV-30); `uur_week` ook in `corrigeerbaar` (`hulp.mjs:82`) |
| `care_contract` | Care-contracten | `023-care-contracten.sql` | gelezen in `server.mjs:893` |
| `factuur_regel`, `declaratie` | Factuurregels en bonnen | zie de modules facturen en declaraties | gelezen door `corrigeerbaar` (`hulp.mjs:79-85`) |
| `open_kern` | De kern per mailgesprek voor Open | `1230-open-kern.sql` | `server.mjs:621-623` (module vandaag-en-dag) |
| `mailboxes`, `gmail_connections`, `gmail_sync_state` | De stand van de Gmail-sync | zie module mail-kern | gelezen door `GET /api/achtergrond` (`server.mjs:692-693`) |
| `learning.profiel` | De startdatum in Learning | zie module learning | gelezen door `GET /api/ik` (`server.mjs:678`) |
| `instelling` | Instellingen op sleutel | `011-facturen.sql` | gelezen door de taak `feedback-kijker` (`server.mjs:2228`) |
| `projectnotitie` | Notities bij een project | `1148-projectnotitie.sql` | één UPDATE bij de start (`server.mjs:2297`) |
| `projecttaak_notion` | zie module projecten | niet opgezocht | gelezen in `server.mjs:2070`, in het blok van een achtergrondtaak van Werk |
| `pg_constraint`, `pg_attribute` | De catalogus van PostgreSQL | geen migratie | gelezen bij het verwijderen van een account (`server.mjs:817-819`) |

## Eenheden en vaste afspraken

- Uren in hele minuten, geld in hele centen als tekst over JSON (kop van `server.mjs:7`; `numeric` blijft tekst, `db.mjs:9`).
- Een datum is de tekst `JJJJ-MM-DD`, ook uit de database (`db.mjs:10`); alleen de jaren 2000 tot en met 2099 zijn geldig (`hulp.mjs:6-8`).
- Een id is een geheel getal van 1 tot en met 2147483647 (`hulp.mjs:9`); in een pad hooguit negen cijfers (`server.mjs:1616`).
- De sleutel van een bon is een UUID (`server.mjs:1141`); de hash is sha256 in hex (`server.mjs:1146`).
- Tijden in het log zijn `toISOString()` (UTC). Uren van de dag voor taken worden berekend in de tijdzone `Europe/Amsterdam` (`server.mjs:1817`).
- De instelling `dzt.ik` op de transactie draagt het id van de gebruiker voor triggers (`server.mjs:1152`).
