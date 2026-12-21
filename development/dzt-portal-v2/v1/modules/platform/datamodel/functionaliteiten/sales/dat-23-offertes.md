# DAT-23 Offertes en offerteversies

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De offerte (de familie plus het lopende concept), de onveranderlijke uitgegeven versies, de mail waarmee een offerte is klaargezet, het offertedossier, de tekeningen en de lessen uit de review.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/001-basis.sql`, `migraties/005-offerteversies.sql`, `migraties/014-offerte-mail.sql`, `migraties/510-offertedossier.sql`, `migraties/986-offerte-lang.sql`, `migraties/1000-offerte-review.sql`. Later gewijzigd met ALTER TABLE in `migraties/002-geld-en-minuten.sql:19`, `migraties/004-audit-en-idempotentie.sql:30`, `migraties/012-offerte-calculatie.sql:3`, `migraties/603-offerte-import.sql:3`, `migraties/983-notion-producten.sql:15`, `migraties/985-offerte-soort.sql:3`, `migraties/1013-termijnen-en-verwijderen.sql:10`, `migraties/1156-orders.sql:4`, `migraties/1158-offerte-harvest-estimate.sql:4`, `migraties/1288-offerte-html.sql:4`, `migraties/1294-offerte-hoofdstukken.sql:5`, `migraties/1299-offerte-raming.sql:3`, `migraties/1300-offerte-html-groter.sql:3` (per bestand de eerste regel).
- **Regels:**
  - Een uitgegeven offerteversie is onveranderlijk: alleen de status mag één keer van `uitgegeven` naar `akkoord`, `afgewezen` of `vervallen` met het bewijs erbij (`migraties/005-offerteversies.sql:38-52`).
  - Wissen van een versie is in drie stappen verruimd. Eerst nooit (`migraties/005-offerteversies.sql:40-42`). Daarna wel voor een versie met `kit_versie = import` zonder akkoord (`migraties/604-offerte-import-verwijderen.sql:8-10`). Daarna ook als de instelling `dzt.offerte_wissen` op `ja` staat en de versie geen akkoord heeft (`migraties/1013-termijnen-en-verwijderen.sql:27-29`).
  - De app-rol heeft geen DELETE op `offerte_versie` (`migraties/007-rechten-runtime-rol.sql:14`; `toets.mjs:1430`). Wissen gaat via drie functies die als eigenaar draaien (SECURITY DEFINER) en zelf de voorwaarden nalopen: `offerte_import_versies_wissen` (`migraties/604-offerte-import-verwijderen.sql:25-44`), `offerte_import_terug` (`migraties/1012-offerte-import-terug.sql:7-22`) en `offerte_wissen` (`migraties/1013-termijnen-en-verwijderen.sql:41-61`). PUBLIC mag ze niet uitvoeren; `dzt_uren` wel.
  - `offerte_wissen` weigert bij een akkoord, een project of een factuur en wist daarna versies, mail, dossier en de offerte zelf (`migraties/1013-termijnen-en-verwijderen.sql:44-56`).
  - De code roept twee van de drie functies aan (`sales.mjs:277`, `sales.mjs:864`); een aanroep van `offerte_import_versies_wissen` is in de `.mjs`-bestanden buiten de toetsen niet gevonden.
  - Het totaal van een versie is netto plus btw en een versie heeft een besluitmoment precies als hij niet meer `uitgegeven` is (`migraties/005-offerteversies.sql:33-34`).
  - Bedragen staan in centen als tekst in de JSON van de regels; btw staat in basispunten (`migraties/002-geld-en-minuten.sql:15-21`).
  - Een offerte zonder kans krijgt bij toevoegen of bij een wijziging van klant of nummer de kans van dezelfde klant die het offertenummer noemt, als dat er precies één is (`migraties/1280-offerte-kans-koppelen.sql:9-21`).
  - De standaardwaarde van de kolom `onze_referentie` bevat een naam en een e-mailadres (`migraties/001-basis.sql:125-126`; namen niet overgenomen).
- **Gegevens:** 6 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), acquisitie, beveiliging, dag, financien, kantoor, ketens, klanten, klantportaal, licentie, mail, ontvangst, oplevering, opvolgen, orders, pakbon, po, regels, salesapp, salesdb, scherm, scripts, urenmcp, vraagdzt, webofferte, werk, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/001-basis.sql` (helemaal); `migraties/005-offerteversies.sql` (helemaal); `migraties/604-offerte-import-verwijderen.sql:1-44`; `migraties/1012-offerte-import-terug.sql:1-22`; `migraties/1013-termijnen-en-verwijderen.sql:20-61`; `migraties/1280-offerte-kans-koppelen.sql:5-22`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `offerte` | `migraties/001-basis.sql:107` | `id`, `jaar`, `volgnr`, `nummer`, `versie`, `deal_id`, `status`, `taal`, `datum`, `geldig_tot`, `titel`, `sub`, `tagline`, `scope`, `factuur_aan`, `contact`, `contact_label`, `onze_referentie`, `Director`, `regels`, `opmerkingen`, `waarschuwingen`, `verboden`, `btw`, `aanbevolen`, `pdf`, `controle`, `pdf_gemaakt`, `gemaakt`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `offerte_versie` | `migraties/005-offerteversies.sql:14` | `id`, `offerte_id`, `versie`, `status`, `snapshot`, `snapshot_sha256`, `pdf`, `pdf_sha256`, `kit_versie`, `netto_cent`, `btw_cent`, `totaal_cent`, `uitgegeven_door`, `uitgegeven_op`, `besluit_bewijs`, `besluit_door`, `besluit_op` | lezen, toevoegen, wijzigen |
| `offerte_mail` | `migraties/014-offerte-mail.sql:4` | `id`, `offerte_id`, `versie`, `gebruiker_id`, `aan`, `onderwerp`, `bestandsnaam`, `pdf_sha256`, `draft_id`, `status`, `reden`, `gemaakt_op`, `weg_gezien_op`, `verstuurd_op`, `message_id` | alles (lezen, toevoegen, wijzigen, wissen) |
| `offerte_inkoop` | `migraties/510-offertedossier.sql:11` | `id`, `offerte_id`, `leverancier`, `adres`, `draft_id`, `gmail_thread`, `verstuurd_op`, `stand`, `opvolgen_op`, `laatste_antwoord_op`, `opvolg_op`, `opvolg_code`, `bellen_op`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `offerte_tekening` | `migraties/986-offerte-lang.sql:6` | `id`, `offerte_id`, `bijschrift`, `beeld`, `gemaakt_door`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `offerte_les` | `migraties/1000-offerte-review.sql:7` | `id`, `tekst`, `gemaakt_door`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `offerte_kans_koppel` | `offerte` | BEFORE INSERT OR UPDATE OF klant_id, nummer | `offerte_kans_koppel` | `migraties/1280-offerte-kans-koppelen.sql:21` |
| `offerteversie_slot` | `offerte_versie` | BEFORE UPDATE OR DELETE | `offerteversie_slot` | `migraties/005-offerteversies.sql:52` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `offerte_aanvraag_eenmaal` | `offerte` | `migraties/510-offertedossier.sql:10` |
| `offerte_mail_een_klaar` | `offerte_mail` | `migraties/014-offerte-mail.sql:22` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `offerte_kans_koppel` (elke definitie; de laatste geldt) | `migraties/1280-offerte-kans-koppelen.sql:15` |
| functie `offerteversie_slot` (elke definitie; de laatste geldt) | `migraties/005-offerteversies.sql:38`, `migraties/604-offerte-import-verwijderen.sql:6`, `migraties/1013-termijnen-en-verwijderen.sql:25` |
| migratie `001-basis.sql` | `migraties/001-basis.sql:1` |
| migratie `005-offerteversies.sql` | `migraties/005-offerteversies.sql:1` |
| migratie `014-offerte-mail.sql` | `migraties/014-offerte-mail.sql:1` |
| migratie `510-offertedossier.sql` | `migraties/510-offertedossier.sql:1` |
| migratie `986-offerte-lang.sql` | `migraties/986-offerte-lang.sql:1` |
| migratie `1000-offerte-review.sql` | `migraties/1000-offerte-review.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
