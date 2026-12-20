# Beveiliging: gegevens

**Module:** [Beveiliging](beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De migratie van een tabel van een andere module komt uit [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md); die migraties zijn niet gelezen.

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `advisory` | Eén openbare melding: `sleutel` (een CVE-nummer of `msrc-maand:<jjjj-Mmm>`), `bron` (`cve` of `msrc`), `fabrikant`, `titel`, `omschrijving`, `producten` (JSON), `ernst` (laag, middel, hoog, kritiek), `score`, `misbruikt`, `link`, `samenvatting`, `gepubliceerd`, `bijgewerkt`, `gezien` | `migraties/1435-securitybot.sql:8-25` | geschreven in `beveiliging/bot.mjs:36`, `beveiliging/bot.mjs:52`, `beveiliging/bot.mjs:215`; gelezen in `beveiliging/bot.mjs` en `beveiliging/melding.mjs` |
| `advisory_treffer` | Per melding per klant één rij: `project_id`, `apparaten` (id's uit `projectdoc`), `zekerheid` (zeker, waarschijnlijk), `contract`, `stand` (schaduw, nieuw, ticket, offerte, nee), `werkitem_id`, `offerte_id`, `gemaakt`, `gewijzigd`, `gemeld`, `gemaild`, `mail_voorstel` | `migraties/1435-securitybot.sql:29-44`; kolommen in `migraties/1445-securitybot-melding.sql:6-9` | geschreven in `beveiliging/bot.mjs:110-119`, `beveiliging/bot.mjs:183`, `beveiliging/bot.mjs:289`, `beveiliging/bot.mjs:297`, `beveiliging/bot.mjs:336`, `beveiliging/melding.mjs:53`, `beveiliging/melding.mjs:82`, `beveiliging/melding.mjs:153`; gelezen door de module Mail in `mail/stapel.mjs:283` |
| `projectdoc_software` | Per apparaat en product (`windows`, `dotnet`, `xprotect`, `teamviewer`) de versie, de bron (`hand`, `neryx`), wie en wanneer | `migraties/1435-securitybot.sql:48-56` | geschreven in `beveiliging/bot.mjs:316-318`; gelezen in `beveiliging/bot.mjs:95`, `beveiliging/bot.mjs:304` en door de module Licentie in `licentie/licentie.mjs:337` |
| `beveiliging_cursor` | Per bron (`cve`, `msrc`, `kev`) waar de bot gebleven is en wanneer | `migraties/1435-securitybot.sql:59-63` | `beveiliging/bot.mjs:30-32`, `beveiliging/bot.mjs:268` |
| `beveiliging_dagmail` | Per dag één rij: `stand` (bezig, verstuurd, onbekend, mislukt), het aantal treffers, het tijdstip | `migraties/1445-securitybot-melding.sql:12-17` | `beveiliging/melding.mjs:76-81` |
| `beveiliging_teammail` | Per melding één rij: `stand` (bekend, schaduw, bezig, verstuurd, onbekend, mislukt), het aantal ontvangers, het aantal klanten, het tijdstip | `migraties/1485-securitybot-teammail.sql:9-18` | `beveiliging/melding.mjs:224-241`, `beveiliging/bot.mjs:343` |

## Tabellen van andere modules

| Tabel | Wat deze module ermee doet | Gemaakt in (migratie) | Vindplaats in deze module |
|---|---|---|---|
| `feature_flag` | Leest de vijf vlaggen; het script op de opdrachtregel schrijft er drie | `006-koppelingen-en-flags.sql` | `beveiliging/bot.mjs:26-27`, `beveiliging/bot.mjs:329`, `beveiliging/melding.mjs:75`, `beveiliging/melding.mjs:127`, `beveiliging/melding.mjs:161`, `beveiliging/melding.mjs:220` |
| `projectdoc` | Leest de apparaten: soort, naam, merk, model, firmware, notitie, IP-adres | `1138-projectdoc.sql` | `beveiliging/bot.mjs:90-93`, `beveiliging/bot.mjs:141`, `beveiliging/bot.mjs:313`, `beveiliging/melding.mjs:142`, `beveiliging/melding.mjs:167` |
| `project`, `klant` | Leest actief, demo, naam, `via_klant_id` | `001-basis.sql` | `beveiliging/bot.mjs:92-93`, `beveiliging/bot.mjs:130`, `beveiliging/bot.mjs:241`, `beveiliging/melding.mjs:128-130` |
| `care_contract` | Leest het lopende contract en de vaste techneut | `023-care-contracten.sql` | `beveiliging/bot.mjs:114` (via `CARE_SQL`), `beveiliging/bot.mjs:129-131` |
| `gebruiker`, `rol_permissie` | Leest de eigenaar, het team en de ontvangers | `001-basis.sql`, `003-identiteit-en-rechten.sql` | `beveiliging/bot.mjs:135`, `beveiliging/bot.mjs:230`, `beveiliging/melding.mjs:44-45`, `beveiliging/melding.mjs:132`, `beveiliging/melding.mjs:214-216` |
| `werkitem` | Schrijft een ticket via `maakTicket` met de bron `beveiliging`; leest sleutel en status | `1020-werk.sql`; de bron in `migraties/1435-securitybot.sql:66-67` | `beveiliging/bot.mjs:179-181`, `beveiliging/bot.mjs:242`, `beveiliging/melding.mjs:164` |
| `offerte` | Schrijft een concept via de route van Sales; leest het nummer | `001-basis.sql` | `beveiliging/bot.mjs:287`, `beveiliging/bot.mjs:242` |
| `mail_drafts` | Schrijft het mailvoorstel met `voorstel = 'beveiliging'` | `106-mail-concepten.sql`; de soort in `migraties/1445-securitybot-melding.sql:32-39` | `beveiliging/melding.mjs:146-152` |
| `inbox` | Schrijft belletjes via `inbox_meld` met de soort `beveiliging` | `migraties/1080-inbox.sql:25`; de soort in `migraties/1445-securitybot-melding.sql:19-26` | `beveiliging/melding.mjs:48`, `beveiliging/melding.mjs:50` |
| `audit_event` | Schrijft via `audit` | niet nagegaan | `beveiliging/bot.mjs:182`, `beveiliging/bot.mjs:290`, `beveiliging/bot.mjs:298`, `beveiliging/bot.mjs:319` |
| `klant_contact`, `app_users`, `mailbox_grants` | Leest via `contactenVan` en `mailboxVan` van de module Voortgang | niet nagegaan | `beveiliging/melding.mjs:133`, `beveiliging/melding.mjs:140`, `voortgang/routes.mjs:57-58`, `voortgang/routes.mjs:108` |
| `support_dienst`, `teambord_modus` | Leest via `dienstNu` van de module Werk | niet nagegaan | `beveiliging/bot.mjs:133`, `werk/escalatie.mjs:76-81` |

## Eenheden en vaste afspraken

- De sleutel van een melding is een CVE-nummer of `msrc-maand:<jjjj-Mmm>`; de tabel dwingt die vorm af (`migraties/1435-securitybot.sql:10`).
- `advisory.producten` heeft twee vormen: bij de bron `cve` een lijst van fabrikant, product en versiebereiken; bij de bron `msrc` een lijst van Windows-versie en KB-nummers (`beveiliging/bot.mjs:40`, `beveiliging/bot.mjs:99`, `beveiliging/bronnen.mjs:40-41`, `beveiliging/bronnen.mjs:85`).
- De raming is in minuten (`beveiliging/match.mjs:184-193`); de termijn in werkdagen (`beveiliging/match.mjs:177-181`).
- Datums zijn `JJJJ-MM-DD` in Nederlandse tijd (`beveiliging/bot.mjs:22`, `beveiliging/melding.mjs:24`).
- `advisory.gezien` is het moment van de eerste keer bewaren; het bijwerken van een melding verandert het niet (`migraties/1435-securitybot.sql:23`, `beveiliging/bot.mjs:38-39`).
- Een treffer verwijst met `ON DELETE SET NULL` naar ticket, offerte en mailconcept; met `ON DELETE CASCADE` naar de melding (`migraties/1435-securitybot.sql:31`, `migraties/1435-securitybot.sql:38-39`, `migraties/1445-securitybot-melding.sql:9`).
- De migraties van deze module geven de databaserol `dzt_uren` op `advisory`, `advisory_treffer`, `beveiliging_cursor` en `beveiliging_teammail` lezen, toevoegen en wijzigen; verwijderen noemen ze alleen bij `projectdoc_software` (`migraties/1435-securitybot.sql:76-80`, `migraties/1485-securitybot-teammail.sql:25-27`). Voor `beveiliging_dagmail` staat in `migraties/1445-securitybot-melding.sql` geen GRANT. Daarnaast geeft `migraties/007-rechten-runtime-rol.sql:11` die rol standaard lezen, toevoegen, wijzigen en verwijderen op nieuwe tabellen. De code verwijdert rijen uit `advisory_treffer` (`beveiliging/bot.mjs:110`). Welke rechten de rol in productie op deze tabellen heeft is `[onbekend]`.
- `beveiliging_cursor.stand` is `NOT NULL` (`migraties/1435-securitybot.sql:61`); `zetCursor` schrijft `null` als er geen waarde is (`beveiliging/bot.mjs:32`), zie [knelpunten](knelpunten.md) punt 4.
