# NAR-03 Een database archiveren

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een Notion-database wordt een rij in `notion_archief` met de soort `data_source`, de titel en de kolommen (`schema`). De
  rijen van de database zijn eigen pagina's in de zoeklijst (NAR-04) met de database als ouder.
- **Stand in v1:** aan; geen flag.
- **Wie:** zie NAR-01.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de tak `data_source` of `database` in `archiveer` (`notion-archief/archiveer.mjs:113-120`).
- **Regels:**
  - De soort is altijd `data_source`, ook als Notion `database` geeft (`notion-archief/archiveer.mjs:115`,
    `migraties/1211-notion-archief.sql:8`).
  - `schema` krijgt de `properties` van de database; verder ouder, titel, url, `gemaakt` en `bewerkt` (`notion-archief/archiveer.mjs:114-117`).
  - Een bestaande rij wordt overschreven en `fout` leeggemaakt (`notion-archief/archiveer.mjs:116`).
  - Van een database worden geen blokken, opmerkingen of bestanden gelezen (`notion-archief/archiveer.mjs:118-119`).
  - Telt mee in `tel.databases` (`notion-archief/archiveer.mjs:118`).
- **Gegevens:** schrijft `notion_archief`.
- **Toets:** `notion-archief/toets.mjs:22-23`, `notion-archief/toets.mjs:68` (`schema` bewaard).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak database | `notion-archief/archiveer.mjs:113` |
