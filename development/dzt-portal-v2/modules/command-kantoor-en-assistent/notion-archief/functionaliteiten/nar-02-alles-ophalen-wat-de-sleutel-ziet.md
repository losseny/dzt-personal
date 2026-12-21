# NAR-02 Alles ophalen wat de Notion-sleutel ziet

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de ronde vraagt Notion om de volledige zoeklijst: elke pagina, databaserij en database die de sleutel mag zien. Elk item
  wordt daarna als database (NAR-03) of als pagina (NAR-04) verwerkt.
- **Stand in v1:** aan; geen flag.
- **Wie:** zie NAR-01.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `archiveer` (`notion-archief/archiveer.mjs:96-102`) met `POST /v1/search` bij Notion.
- **Regels:**
  - De zoekvraag heeft geen filter: alleen `page_size: 100` en de cursor; de ronde bladert tot `has_more` onwaar is
    (`notion-archief/archiveer.mjs:98-102`).
  - De hele lijst staat eerst in het geheugen voordat er iets wordt geschreven (`notion-archief/archiveer.mjs:96`,
    `notion-archief/archiveer.mjs:100`, `notion-archief/archiveer.mjs:108`).
  - Wat de sleutel niet ziet, komt niet in de lijst en wordt niet aangeraakt; rijen die al in het archief staan maar niet meer in de
    lijst voorkomen, blijven staan: er is geen `DELETE` in de ronde `[gecontroleerd]` (`notion-archief/archiveer.mjs:95-152`).
  - Een item met `object` `data_source` of `database` is een database; al het andere een pagina (`notion-archief/archiveer.mjs:113`).
  - Het id van Notion wordt omgezet naar de vorm van een uuid met streepjes en in kleine letters (`uuid`, `notion-archief/archiveer.mjs:17`,
    `notion-archief/archiveer.mjs:110`).
  - De ouder wordt bewaard als soort (`workspace`, `page_id`, `data_source_id`, `database_id`, `block_id`) en id; bij `workspace` of een id
    dat niet op een uuid lijkt, blijft het id leeg (`ouderVan`, `notion-archief/archiveer.mjs:72`; soorten volgens
    `migraties/1211-notion-archief.sql:9`).
  - De titel komt uit het veld van het type `title` bij een pagina, of uit `title` bij een database (`titelVan`,
    `notion-archief/archiveer.mjs:66-70`).
  - De versie van de Notion-API is `2025-09-03` (`notion-archief/archiveer.mjs:16`, `notion-archief/archiveer.mjs:27`).
- **Gegevens:** leest `notion_archief` (wat al bekend is, `notion-archief/archiveer.mjs:104-105`).
- **Toets:** `notion-archief/toets.mjs:19-27`, `notion-archief/toets.mjs:51`, `notion-archief/toets.mjs:57` (vier items gezien).
- **Zekerheid:** `[gecontroleerd]`. Welke pagina's de sleutel in productie niet ziet is `[onbekend]` voor de code; zie
  [verschillen](../verschillen-documentatie-en-code.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Zoeklijst | `notion-archief/archiveer.mjs:98` |
| `uuid` | `notion-archief/archiveer.mjs:17` |
| `ouderVan` | `notion-archief/archiveer.mjs:72` |
| `titelVan` | `notion-archief/archiveer.mjs:66` |
