# DAT-19 Bank, Amex en geldcategorieën

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De import van bankafschriften met hun transacties, de categorieën met een geleerde regel per tegenpartij en de import van de creditcard met de vergoeding per maand.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/017-ritten-export-factuur-amex.sql`, `migraties/021-bank-en-geld.sql`, `migraties/022-geld-categorieen.sql`, `migraties/1291-amex-maand.sql`, `migraties/1330-amex-fleur-mail.sql`. Later gewijzigd met ALTER TABLE in `migraties/941-financien.sql:76`, `migraties/1329-amex-voorstel.sql:4` (per bestand de eerste regel).
- **Regels:**
  - Het formaat van een bankimport is een vaste lijst die in migratie 941 is vervangen (`migraties/941-financien.sql:76-77`).
  - De app-rol krijgt op `amex_fleur_mail` eerst alle rechten ingetrokken (`migraties/1330-amex-fleur-mail.sql:15`).
- **Gegevens:** 9 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), amex, financien, scripts.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/941-financien.sql:76-90`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `bank_import` | `migraties/021-bank-en-geld.sql:5` | `id`, `bestandsnaam`, `sha256`, `formaat`, `afschriften`, `regels`, `nieuw`, `niet_sluitend`, `gemaakt_door`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `bank_afschrift` | `migraties/021-bank-en-geld.sql:18` | `id`, `sleutel`, `rekening`, `van`, `tot`, `begin_cent`, `eind_cent`, `eind_datum`, `sluitend`, `import_id` | alles (lezen, toevoegen, wijzigen, wissen) |
| `bank_transactie` | `migraties/021-bank-en-geld.sql:31` | `id`, `sleutel`, `rekening`, `boekdatum`, `valutadatum`, `bedrag_cent`, `valuta`, `tegen_iban`, `tegen_naam`, `omschrijving`, `referentie`, `soort`, `factuur_id`, `gekoppeld_door`, `gekoppeld_op`, `import_id` | alles (lezen, toevoegen, wijzigen, wissen) |
| `geld_categorie` | `migraties/022-geld-categorieen.sql:4` | `id`, `naam`, `actief` | alles (lezen, toevoegen, wijzigen, wissen) |
| `geld_regel` | `migraties/022-geld-categorieen.sql:12` | `sleutel`, `categorie_id`, `gezet_door`, `gezet_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `amex_import` | `migraties/017-ritten-export-factuur-amex.sql:40` | `id`, `bestandsnaam`, `regels`, `nieuw`, `gemaakt_door`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `amex_transactie` | `migraties/017-ritten-export-factuur-amex.sql:48` | `id`, `sleutel`, `datum`, `omschrijving`, `bedrag_cent`, `kaartlid`, `referentie`, `import_id` | alles (lezen, toevoegen, wijzigen, wissen) |
| `amex_vergoeding` | `migraties/1291-amex-maand.sql:21` | `maand`, `cent`, `betaald_op`, `gezet_door`, `gezet_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `amex_fleur_mail` | `migraties/1330-amex-fleur-mail.sql:3` | `maand`, `stand`, `reden`, `gemaakt`, `gewijzigd` | lezen, toevoegen, wijzigen |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `bank_transactie_factuur_eenmaal` | `bank_transactie` | `migraties/021-bank-en-geld.sql:50` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `017-ritten-export-factuur-amex.sql` | `migraties/017-ritten-export-factuur-amex.sql:1` |
| migratie `021-bank-en-geld.sql` | `migraties/021-bank-en-geld.sql:1` |
| migratie `022-geld-categorieen.sql` | `migraties/022-geld-categorieen.sql:1` |
| migratie `1291-amex-maand.sql` | `migraties/1291-amex-maand.sql:1` |
| migratie `1330-amex-fleur-mail.sql` | `migraties/1330-amex-fleur-mail.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
