# ZOE-02 De zoekvraag: woorden, prefix, accenten en leestekens

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem maakt van de getypte tekst een zoekvraag voor PostgreSQL. Elk woord telt als begin van een woord; alle woorden zijn verplicht. Accenten en hoofdletters tellen niet; leestekens worden spaties.
- **Stand in v1:** aan.
- **Wie:** iedereen die mag zoeken ([ZOE-01](zoe-01-zoeken-door-alle-modules.md)).
- **Schermen:** geen scherm (onderdeel van de route).
- **Routes, functie of taak:** `zoekVraag(tekst)` (`zoek/zoek.mjs:67-71`), de expressies `DOC` per tabel (`zoek/zoek.mjs:48-62`) en de vraagexpressie `Q` (`zoek/zoek.mjs:63`). Deel van `GET /api/zoek`.
- **Regels:**
  - De tekst wordt genormaliseerd (NFKC) en naar kleine letters gezet; alleen reeksen letters en cijfers blijven over, zodat er nooit een operator van `to_tsquery` uit de invoer meekomt (`zoek/zoek.mjs:66-68`).
  - Dubbele woorden vallen weg; hooguit de eerste 6 woorden tellen, elk afgekapt op 40 tekens (`zoek/zoek.mjs:69`).
  - Zijn de woorden samen korter dan 2 tekens, dan is er geen zoekvraag (`null`) (`zoek/zoek.mjs:70`).
  - Elk woord wordt `woord:*` (prefix); de woorden worden verbonden met `&` (`zoek/zoek.mjs:70`).
  - De tekst per tabel wordt een `to_tsvector` met de configuratie `simple` (geen stamming) (`zoek/zoek.mjs:42`, `zoek/zoek.mjs:47`).
  - Eerst gaat de tekst door `zoek_unaccent`, daarna worden de tekens `-@.<>"/_:,;()` spaties (`zoek/zoek.mjs:44-47`). De zoekvraag gaat door dezelfde functie `zoek_unaccent` (`zoek/zoek.mjs:63`).
  - `zoek_unaccent` is een `IMMUTABLE` functie om de extensie `unaccent` (`migraties/1060-zoeken-accenten.sql:5-7`).
  - De expressies in `DOC` moeten letterlijk gelijk zijn aan de GIN-indexen in de migraties, anders gebruikt PostgreSQL de index niet (`zoek/zoek.mjs:7-8`). De toets vergelijkt ze met `migraties/1060-zoeken-accenten.sql` en `migraties/1356-mail-zoeken-hele-tekst.sql` (`zoek/toets.mjs:15-17`).
  - Lange velden tellen deels mee: van een ticket de eerste 2000 tekens van de omschrijving, van een notitie de eerste 20000 tekens, van een concept de eerste 2000 tekens, van een kennisartikel de eerste 20000 tekens van de inhoud; van een mailbericht de hele tekst (`zoek/zoek.mjs:52-60`).
- **Gegevens:** de indexen `zoek_klant`, `zoek_project`, `zoek_projectstap`, `zoek_werkitem`, `zoek_notitie`, `zoek_dossier_item`, `zoek_offerte`, `zoek_factuur`, `zoek_mail_threads`, `zoek_mail_messages`, `zoek_mail_drafts`, `zoek_kennis_item` en `zoek_klant_document` (`migraties/1060-zoeken-accenten.sql:8-33`; `zoek_mail_messages` opnieuw in `migraties/1356-mail-zoeken-hele-tekst.sql:3-4`).
- **Toets:** `zoek/toets.mjs` (puur: regels 8-17; accenten: regel 148).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zoekVraag` | `zoek/zoek.mjs:67` |
| `DOC` (tekst per tabel) | `zoek/zoek.mjs:48` |
| `v` (tsvector met unaccent en translate) | `zoek/zoek.mjs:47` |
| `Q` | `zoek/zoek.mjs:63` |
| Eerste indexen | `migraties/1058-zoeken.sql:6-18` |
| Indexen zonder accenten en `zoek_unaccent` | `migraties/1060-zoeken-accenten.sql:5-33` |
| Index op de hele tekst van een mailbericht | `migraties/1356-mail-zoeken-hele-tekst.sql:3-4` |
