# Kansen: gegevens

**Module:** [Kansen](kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `deal` | Eén saleskans: naam, fase, klant, partner, project, eigenaar, `waarde_cent`, kans, verwacht (sluiting), verzonden, laatste contact, documentnummer, e-mail, land, prioriteit, samenvatting, scope, archetype, projectnaam, vijf dossiervelden, `brongegevens`, `notion_id`, `attio_id`, bron, `twijfel`, vier tijden, `row_version` | `migraties/001-basis.sql:91`; kolommen in `migraties/002-geld-en-minuten.sql:11-13`, `migraties/1070-sales-db.sql:5-22`, `migraties/1166-saleskansen.sql:6-37`, `migraties/1167-saleskans-partner.sql:3-4` | geschreven alleen door `salesdb/kansen.mjs` en `salesdb/import.mjs`; gelezen door die, `opvolgen/routes.mjs`, `salesapp/routes.mjs`, `klanten/routes.mjs` (via `leesKansen`) |
| `deal_actie` | Vervolgacties: actie, deadline, status (open, klaar, vervallen), `notion_id` uit de import, wie, `klaar_op` | `migraties/1166-saleskansen.sql:41` | `salesdb/kansen.mjs`, `salesdb/import.mjs`, `opvolgen/routes.mjs` (lezen) |
| `deal_contact` | Contactmomenten: dag, soort, notitie, wie | `migraties/1166-saleskansen.sql:55` | `salesdb/kansen.mjs` |
| `deal_notitie` | Notities met auteur | `migraties/1166-saleskansen.sql:67` | `salesdb/kansen.mjs` |
| `deal_historie` | Per wijziging: actie, veld, oud, nieuw, auteur | `migraties/1166-saleskansen.sql:76` | `salesdb/kansen.mjs`, `salesdb/import.mjs` |
| `deal_opvolging` | Wat Opvolgen deed: status, actie (met `tot`) of concept (met `extern_id` van Gmail); `deal_id` als tekst en `deal_ref` | `migraties/504-opvolgen.sql:4`; `migraties/1070-sales-db.sql:25`; `migraties/1166-saleskansen.sql:90-91` | `opvolgen/routes.mjs`, `salesdb/import.mjs` (omzetten), `scripts/opvolgen.mjs` (tellen) |
| `acquisitie_lead` | Per LinkedIn-lead: fit, signaal, directheid, grondslag, afmelding, de week van de wachtrij | `migraties/1065-acquisitie.sql:37` | `acquisitie/routes.mjs` |
| `acquisitie_feit` | Feiten van de kennisbank met bron en status | `migraties/1065-acquisitie.sql:8` | `acquisitie/routes.mjs` |
| `acquisitie_bewijs` | Cases met scope en status | `migraties/1065-acquisitie.sql:23` | `acquisitie/routes.mjs` |
| `web_aanvraag` | Aanvragen van neryx.io: naam, organisatie, e-mail, telefoon, pakket, bericht, taal, land, ontvangen, stand | `migraties/1225-webaanvraag.sql:6` | `webaanvraag/aanvraag.mjs`, `scripts/webaanvraag.mjs` |
| `web_aanvraag_afgekeurd` | Sleutels die de keuring niet haalden | `migraties/1613-webaanvraag-afgekeurd.sql:5` | `webaanvraag/aanvraag.mjs`, `achtergrond.mjs:274` (opruimen) |
| `instelling` (sleutel `acquisitie`) | De capaciteit per week | `011-facturen.sql` (tabel, volgens `inventaris/tabellen/tabellen.md`); rij in `migraties/1065-acquisitie.sql:56` | `acquisitie/routes.mjs` |
| `feature_flag` | `salesapp`, `cc.opvolgen`, `sales.eigen_pipeline` | `006-koppelingen-en-flags.sql` | via `vlag`; de scripts |
| `audit_event` | De audit-acties van de module (zie [regels en grenzen](regels-en-grenzen.md)); ook gelezen voor idempotentie en "één AI-voorstel per dag" | niet gelezen | `salesapp/routes.mjs:92`, `salesapp/routes.mjs:108` |

Gelezen uit andere modules: `klant`, `project`, `gebruiker`, `externe_ref` (Notion-id van een klant of project), `offerte`, `offerte_versie`, `kantoor_lead`, `finance.instelling` (`kansen`), `mail_afzender_regels`, `app_users`, `mailbox_grants`, `mailboxes`, `rol_permissie`. Geschreven in andere modules: `offerte.deal_id` (door de import, `salesdb/import.mjs:137`), `mail_drafts` (AI-voorstel, `salesapp/routes.mjs:120-124`), `inbox` (belletje en gelezen, `webaanvraag/aanvraag.mjs:93-94`, `webaanvraag/aanvraag.mjs:112-114`).

**Eenheden en vaste afspraken**

- Bedragen van een kans in hele centen in `deal.waarde_cent` (`migraties/002-geld-en-minuten.sql:11`); de API en de schermen gebruiken euro's (`salesdb/kansen.mjs:77`, `salesdb/kansen.mjs:98`). De waarde is een raming exclusief btw (`migraties/001-basis.sql:90`, `salesdb/kansen.mjs:51`). Onbekend is null, nooit 0 (`salesdb/kansen.mjs:11`, `salesdb/kern.mjs:8-9`).
- Kans in procenten, heel getal 0 tot 100 (`migraties/1166-saleskansen.sql:7`).
- Datums als tekst JJJJ-MM-DD uit de database (`salesdb/kansen.mjs:79`); "vandaag" is de dag in Europe/Amsterdam (`salesdb/kansen.mjs:31`, `opvolgen/routes.mjs:18`).
- Vier tijden blijven gescheiden: `laatste_contact` (alleen een contactmoment of de import), `gewijzigd` en `dzt_bewerkt` (een wijziging in DZT), `ingelezen_op` en `notion_bewerkt` (de import), de opvolgdatum (de eerstvolgende open actie) (`salesdb/kansen.mjs:10-12`, `migraties/1166-saleskansen.sql:23-27`).
- Het blijvende id van een kans is `deal.id`; `notion_id` en `attio_id` zijn unieke externe sleutels (`migraties/1166-saleskansen.sql:1-3`, `migraties/1166-saleskansen.sql:14`, `migraties/1070-sales-db.sql:13`).
- Fases: Lead, Qualified, Proposal, Negotiation, Closed (gewonnen), Lost (`opvolgen/kern.mjs:14`, `migraties/1070-sales-db.sql:9`).
- Een kans zonder klant mag alleen met een reden in `twijfel` (`migraties/1166-saleskansen.sql:32-33`).
