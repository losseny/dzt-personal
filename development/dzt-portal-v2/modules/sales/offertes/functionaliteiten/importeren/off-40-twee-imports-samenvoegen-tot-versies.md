# OFF-40 Twee imports samenvoegen tot versies (beheerscript)

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerscript maakt van een losse import (`<van>`) de nieuwe versie van een bestaande import (`<naar>`) van dezelfde klant,
  zoals de import met "nieuwe versie van" dat bij het importeren doet (OFF-26). `<van>` verdwijnt; `<naar>` krijgt nummer, inhoud en PDF van
  `<van>`. Zonder `--doe` is het een dry run: alles gebeurt in een transactie die wordt teruggedraaid. Het script toont de stand van beide
  offertes ervoor en erna. Er gaat niets naar de klant (`scripts/offerte-versie-samenvoegen.mjs:1-4`).
- **Stand in v1:** aan als los script; geen route, geen taak en geen npm-script (zoeken op de bestandsnaam gaf alleen het script zelf en
  `sql-poort.json:209`). `[gecontroleerd]`.
- **Wie:** wie het script op de machine draait met toegang tot de database. Het opent de database als de app (rol `runtime`, gebruiker
  `dzt_uren`, of `UREN_PG`) (`scripts/offerte-versie-samenvoegen.mjs:10`, `db.mjs:16-26`). Er is geen controle op een recht in het
  portaal. In de audit staat de eerste actieve admin, niet wie het script draaide (`scripts/offerte-versie-samenvoegen.mjs:30`,
  `scripts/offerte-versie-samenvoegen.mjs:42`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `node scripts/offerte-versie-samenvoegen.mjs <van> <naar> [--doe]` (`scripts/offerte-versie-samenvoegen.mjs:1`,
  `scripts/offerte-versie-samenvoegen.mjs:8`); de databasefunctie `offerte_wissen` (`migraties/1013-termijnen-en-verwijderen.sql:41-57`).
- **Regels:**
  - `<van>` en `<naar>` moeten hele getallen zijn en verschillen; anders de gebruiksregel en afsluitcode 2
    (`scripts/offerte-versie-samenvoegen.mjs:9`);
  - beide offertes worden met `FOR UPDATE` gelezen in één transactie (`scripts/offerte-versie-samenvoegen.mjs:20-22`);
  - beide moeten bestaan, beide `bron = 'import'` en bij dezelfde klant horen (`scripts/offerte-versie-samenvoegen.mjs:24-26`);
  - `<van>` moet een concept zonder project zijn en zelf geen vaste versies hebben (`scripts/offerte-versie-samenvoegen.mjs:27-28`);
  - `<naar>` mag niet op akkoord staan, "akkoord is definitief" (`scripts/offerte-versie-samenvoegen.mjs:29`); of `<naar>` een project
    heeft, wordt niet gecontroleerd (`scripts/offerte-versie-samenvoegen.mjs:24-29`);
  - staat `<naar>` niet op concept, dan vervalt zijn open vaste versie (status `uitgegeven`) met de reden "vervangen door nieuwe versie" en
    gaat de versie plus één; bij een concept blijft het versienummer gelijk (`scripts/offerte-versie-samenvoegen.mjs:33-35`,
    `scripts/offerte-versie-samenvoegen.mjs:40`). De database laat die ene overgang van `uitgegeven` naar `vervallen` toe
    (`migraties/1013-termijnen-en-verwijderen.sql:31-37`);
  - `<van>` wordt eerst gewist met `offerte_wissen`, omdat het nummer uniek is (`scripts/offerte-versie-samenvoegen.mjs:36`,
    `migraties/001-basis.sql:111`); de functie weigert bij akkoord, project of factuur en wist ook `offerte_mail` en `offerte_inkoop`
    (`migraties/1013-termijnen-en-verwijderen.sql:44-54`); `dzt_uren` mag de functie uitvoeren (`migraties/1013-termijnen-en-verwijderen.sql:58-61`);
  - `<naar>` krijgt van `<van>`: nummer, taal, datum, geldig tot, titel, sub, tagline, factuur aan, contact, contactlabel, onze referentie,
    regels, btw, `pdf_versie`, `pdf` en (als de kolom bestaat) `html`; de status wordt `concept`, `controle` leeg, `pdf_gemaakt` en
    `gewijzigd` nu, `row_version` plus één; `deal_id` en `notion_deal_id` alleen als `<van>` ze heeft (`scripts/offerte-versie-samenvoegen.mjs:37-41`);
    kolommen die niet in die lijst staan, houden de waarde van `<naar>`;
  - bestaat de kolom `offerte.html` nog niet (vóór migratie 1288), dan gaat het zonder HTML, zodat de dry run al vóór de uitrol kan
    (`scripts/offerte-versie-samenvoegen.mjs:11-13`, `migraties/1288-offerte-html.sql:4`);
  - de stand ervoor en erna: per offerte id, nummer, versie, status, titel, datum, grootte van de PDF, of er HTML is, de som van
    `bedrag_cent` uit de regels en de vaste versies met status, bewijs, nummer en netto (`scripts/offerte-versie-samenvoegen.mjs:14-18`);
  - audit `offerte.versies_samengevoegd` op `<naar>` met `van` en `klant_id` (`scripts/offerte-versie-samenvoegen.mjs:42`);
  - met `--doe` volgt `COMMIT`, anders `ROLLBACK`; bij een fout `ROLLBACK`, de melding "Niet gedaan" en afsluitcode 1
    (`scripts/offerte-versie-samenvoegen.mjs:44-45`).
- **Gegevens:** leest en schrijft `offerte` en `offerte_versie`; wist via `offerte_wissen` ook `offerte_mail` en `offerte_inkoop` van `<van>`;
  leest `gebruiker` en `information_schema.columns`; schrijft `audit_event`.
- **Toets:** geen toets gevonden. De SQL-poort neemt de twee invoegingen `htmlIs` en `htmlZet` op in de nulmeting (`sql-poort.json:209-212`).
- **Zekerheid:** `[gecontroleerd]`; of en wanneer het script in productie is gedraaid is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Argumenten en `--doe` | `scripts/offerte-versie-samenvoegen.mjs:8-9` |
| `metHtml`, `htmlZet`, `htmlIs` | `scripts/offerte-versie-samenvoegen.mjs:12-13` |
| `STAND`, `toon` | `scripts/offerte-versie-samenvoegen.mjs:14`, `scripts/offerte-versie-samenvoegen.mjs:18` |
| De eisen (`eis`) | `scripts/offerte-versie-samenvoegen.mjs:23-29` |
| `baas` (actor in de audit) | `scripts/offerte-versie-samenvoegen.mjs:30` |
| Vaste versie laten vervallen | `scripts/offerte-versie-samenvoegen.mjs:33-35` |
| `offerte_wissen` en het overnemen | `scripts/offerte-versie-samenvoegen.mjs:36-41` |
| `offerte_wissen`, `offerteversie_slot` | `migraties/1013-termijnen-en-verwijderen.sql:41`, `migraties/1013-termijnen-en-verwijderen.sql:25` |
| Vergelijkbare weg bij de import (`versie_van`) | `sales.mjs:768-777`, `sales.mjs:815-823`, `sales.mjs:281-284` |
