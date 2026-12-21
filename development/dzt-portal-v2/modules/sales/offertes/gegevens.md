# Offertes: gegevens

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `offerte` | De offertefamilie plus het lopende concept: nummer, jaar en volgnr, versie, status, klant, kans (`deal_id`, `notion_deal_id`), project, taal, datum, geldig tot, teksten, `regels`, `opmerkingen`, `waarschuwingen`, `verboden`, `btw_bp`, `aanbevolen`, `raming`, `soort`, `uitleg`, `hoofdstukken`, `calculatie`, `open_punten`, `review`, `betaalschema`, `bron`, `pdf_versie`, `pdf`, `html`, `controle`, `pdf_gemaakt`, `omgezet_op`, `harvest_estimate_id`, `aanvraag_thread`, `streef_op`, `row_version` | `migraties/001-basis.sql:107`; kolommen in `migraties/002-geld-en-minuten.sql:19`, `migraties/004-audit-en-idempotentie.sql:30`, `migraties/005-offerteversies.sql:5-11`, `migraties/012-offerte-calculatie.sql:3`, `migraties/510-offertedossier.sql:4-6`, `migraties/603-offerte-import.sql:3-7`, `migraties/983-notion-producten.sql:15`, `migraties/985-offerte-soort.sql:3`, `migraties/986-offerte-lang.sql:4`, `migraties/1000-offerte-review.sql:3`, `migraties/1013-termijnen-en-verwijderen.sql:10`, `migraties/1158-offerte-harvest-estimate.sql:4`, `migraties/1288-offerte-html.sql:4`, `migraties/1294-offerte-hoofdstukken.sql:5-8`, `migraties/1299-offerte-raming.sql:3`, `migraties/1300-offerte-html-groter.sql:3-4` | geschreven door `sales.mjs`, `offerte-uit-mail.mjs`, het beheerscript `scripts/offerte-versie-samenvoegen.mjs` (OFF-40, `scripts/offerte-versie-samenvoegen.mjs:37-41`); gelezen door die, `termijnen.mjs` en veel andere modules |
| `offerte_versie` | Per uitgegeven versie de vaste snapshot, PDF, HTML, sha256 van beide, kitversie, totalen, uitgever, besluit met bewijs | `migraties/005-offerteversies.sql:14`; `migraties/603-offerte-import.sql:9-13`, `migraties/1288-offerte-html.sql:5`, `migraties/1300-offerte-html-groter.sql:5-6`; trigger `offerteversie_slot` in `migraties/1013-termijnen-en-verwijderen.sql:25` | `sales.mjs`; `scripts/offerte-versie-samenvoegen.mjs` zet een open versie op `vervallen` (`scripts/offerte-versie-samenvoegen.mjs:34-35`) |
| `offerte_tekening` | Tekeningen (PNG) met bijschrift bij een offerte | `migraties/986-offerte-lang.sql:6` | `sales.mjs` |
| `offerte_mail` | Per Gmail-concept: versie, wiens Gmail, aan, onderwerp, bestandsnaam, sha256 van de PDF, concept-id, stand en reden | `migraties/014-offerte-mail.sql:4` | `sales.mjs` (via `volgConcept` ook `gmail.mjs`) |
| `offerte_les` | Lessen voor het volgende concept | `migraties/1000-offerte-review.sql:7` | `sales.mjs`, `offerte-uit-mail.mjs` |
| `offerte_inkoop` | Per leverancier de inkoopvraag van het offertedossier | `migraties/510-offertedossier.sql:11` | gelezen in `sales.mjs:652`; gewist door `offerte_wissen`; eigenaar module `kantoor-hulp` |
| `product` | Producten: code, naam, fabrikant, soort, eenheid, notitie, actief, `opslag_pct`, `notion_id`, `rol`, `prijsregel`, `kenmerken` | `migraties/013-producten.sql:5`; `migraties/983-notion-producten.sql:9-11`, `migraties/1586-productdatabase.sql:88-91` | `producten.mjs`, `producten-notion.mjs`, gelezen door `sales.mjs`, `offerte-uit-mail.mjs` |
| `product_prijs` | Prijsrijen, alleen toevoegen: inkoop, verkoop, MSRP, valuta, geldig vanaf en tot, staffel, leverancier, bron, wie | `migraties/013-producten.sql:16`; `migraties/1586-productdatabase.sql:13-22` | `producten.mjs`, `producten-notion.mjs`, gelezen door `offerte-uit-mail.mjs` |
| `product_media` | Foto, fototype, bron van de foto, specs, datasheet per product | `migraties/981-productmedia.sql:5` | `producten.mjs`, `producten-notion.mjs` |
| `product_rol` | Rollen met hun prijsregel | `migraties/1586-productdatabase.sql:67` | `producten.mjs` |
| `prijsregel`, `prijsregel_historie` | Prijsbeleid (opslag, msrp, vast) en elke wijziging | `migraties/1586-productdatabase.sql:24`, `migraties/1586-productdatabase.sql:34` | `producten.mjs` (historie via trigger) |
| `leverancier`, `leverancier_contact` | Leveranciers en contacten met bron en prijsaanvraag | `migraties/1587-leveranciers.sql:6`, `migraties/1587-leveranciers.sql:18` | `producten.mjs`; gelezen door `kantoor/leveranciers.mjs` |
| `klant` | Stamdata; `betaalschema`, `harvest_id`, `btw_behandeling` | `001-basis.sql`; `migraties/1013-termijnen-en-verwijderen.sql:9` | gelezen door `sales.mjs`, `termijnen.mjs` |
| `deal` | Kansen | `migraties/001-basis.sql:88-104` | gelezen door `sales.mjs` (`kansRef`); eigenaar module `kansen` |
| `project`, `project_taak`, `taak`, `projectfase` | Project bij akkoord | `001-basis.sql` en later | `sales.mjs:287-318` schrijft `project` en `project_taak` |
| `care_contract` | Care-contract bij akkoord | module `care` | `sales.mjs:327` zet techneut en aanspreekvorm |
| `factuur`, `factuur_regel` | Termijnfacturen als concept | `011-facturen.sql`; `migraties/1013-termijnen-en-verwijderen.sql:17-21` | geschreven door `termijnen.mjs`; gelezen door `sales.mjs` |
| `mail_actie`, `mail_actie_beleid`, `mail_threads`, `mailboxes`, `mail_weging`, `mail_messages` | De mailactie `offerteconcept` en de berichten | module `mail-kern`; beleid in `migraties/983-notion-producten.sql:18-25` | `offerte-uit-mail.mjs`; `mail_messages` ook in `producten.mjs:425` |
| `klant_contact` | Contactpersonen | module `klanten` | gelezen in `producten.mjs:430` |
| `audit_event`, `command_receipt` | Audit en de bon per Idempotency-Key | `004-audit-en-idempotentie.sql` | `sales.mjs` leest de audit ook om de maker en de koppeling te bepalen (`sales.mjs:455`, `sales.mjs:653`, `sales.mjs:713`) |
| `gebruiker`, `rol_permissie` | Accounts; de rechten bij de Gmail-controle en de koppeling | `migraties/001-basis.sql:5`, `003-identiteit-en-rechten.sql` | gelezen door `sales.mjs:380`, `sales.mjs:1172`, `producten.mjs` |
| `offerte_web` en verwante tabellen | De webpagina van een versie | `1232-webofferte.sql`, `1320-offerte-link.sql` | gelezen via `webVan` (module `klantportaal`) |

Databasefuncties van deze module: `offerte_import_versies_wissen` (`migraties/604-offerte-import-verwijderen.sql:25`, in de gelezen code niet meer
aangeroepen), `offerte_import_terug` (`migraties/1012-offerte-import-terug.sql:7`), `offerte_wissen` (`migraties/1013-termijnen-en-verwijderen.sql:41`; ook aangeroepen door `scripts/offerte-versie-samenvoegen.mjs:36`),
`offerte_kans_van` en trigger `offerte_kans_koppel` (`migraties/1280-offerte-kans-koppelen.sql:9-21`), trigger `prijsregel_bewaar`
(`migraties/1586-productdatabase.sql:45-51`).

## Eenheden en vaste afspraken

- Bedragen in hele centen (`numeric(20,0)` of tekst in JSON); btw in basispunten, één keer afgerond op het totaal (`sales.mjs:5`,
  `sales.mjs:77-82`).
- De kit rekent in Python-floats; de server vergelijkt in centen (`sales.mjs:1090-1096`).
- `regels` in `offerte` is `[{ omschrijving, bedrag_cent, aantal? }]` (`sales.mjs:1001`); een regel `## Kop` met bedrag 0 is een groepskop
  (`sales.mjs:121`).
- Een import zonder regels heeft totalen `null`, nooit 0 (`sales.mjs:189-190`, `migraties/603-offerte-import.sql:8-13`).
- Een schema is `[{ bp, omschrijving }]`, samen 10000 basispunten (`termijnen.mjs:7-8`).
- Opslag als heel getal: 135 is inkoop maal 1,35 (`migraties/1586-productdatabase.sql:28`).
- Datums als `JJJJ-MM-DD`; "vandaag" in de prijsberekening in Europe/Amsterdam (`producten.mjs:91`).
