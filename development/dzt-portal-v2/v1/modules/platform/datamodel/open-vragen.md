# Datamodel: open vragen en niet onderzocht

**Module:** [Datamodel](datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Alleen een mens kan dit beantwoorden

- Geldt de afspraak "vanaf 1190 een terugscript" nog, of geldt de grens van de bouwpoort (1659)? (`db.mjs:64`, `bouwpoort.json:2`)
- Worden de nummerblokken uit het commentaar (101, 201, 301, 401, 501, 701, 801, 9xx) nog aangehouden, of is het nu het eerstvolgende vrije nummer? (`bouwpoort.mjs:24`)
- Is er in productie ooit een migratie teruggedraaid?
- Zijn er behalve de rechten van de techlead meer wijzigingen rechtstreeks in de productiedatabase gedaan die niet in een migratie staan? (`migraties/1560-techlead-rechten.sql:2-4`)

## Buiten de code

- De stand van `schema_migratie` in productie: welke migraties zijn toegepast en wanneer.
- De werkelijke rechten van `dzt_uren` en `dzt_uren_eigenaar` in productie.
- Welke tabellen in productie gevuld zijn en hoe groot ze zijn.
- Hoe lang een start met nieuwe migraties duurt.

## Niet onderzocht

- De 407 migraties zijn niet elk helemaal gelezen. Helemaal of op de genoemde regels gelezen zijn de bestanden die bij Zekerheid in elk groepsbestand staan; tabellen, kolommen, rechten, triggers, functies, unieke indexen en beveiliging per rij komen uit tellingen over alle bestanden.
- De 62 terugscripts: gelezen zijn 1190, 1560 en 1650. Of de andere precies terugzetten wat hun migratie maakt is niet nagegaan.
- Kolommen die een latere `ALTER TABLE` toevoegt staan niet per kolom in de groepsbestanden, alleen de migratie en de regel.
- Gewone (niet-unieke) indexen, `CHECK`-regels per kolom en verwijzingen tussen tabellen (`REFERENCES`) zijn niet als lijst uitgewerkt.
- Het verschil tussen 384 tabellen in deze module en 349 in de inventaris.
- Welke code elke tabel leest en schrijft: dat staat in de inventaris op basis van een zoekpatroon en bij de modules zelf.
- De toetsen van modules die regels van de database raken zijn niet gelezen.
- De rechten in de groepsbestanden zijn afgeleid met een telling die een `GRANT` via `EXECUTE format` niet meeneemt ([hoe afgeleid](regels-en-grenzen/rechten-van-de-app-rol.md)).
