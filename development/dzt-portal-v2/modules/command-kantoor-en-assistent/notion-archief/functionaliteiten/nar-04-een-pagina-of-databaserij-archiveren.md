# NAR-04 Een pagina of databaserij archiveren met de volledige inhoud

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van elke pagina en elke databaserij bewaart de ronde de velden, alle blokken met al hun kinderen zoals Notion ze geeft en
  dezelfde inhoud als leesbare tekst. Een subpagina of een database binnen een pagina wordt niet als kind gelezen maar is een eigen
  rij met de pagina als ouder.
- **Stand in v1:** aan; geen flag.
- **Wie:** zie NAR-01.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de tak pagina in `archiveer` (`notion-archief/archiveer.mjs:121-132`); `leesBoom`
  (`notion-archief/archiveer.mjs:39-49`) met `GET /v1/blocks/<id>/children` bij Notion; `blokkenNaarTekst` uit `learning/kennis.mjs:45`.
- **Regels:**
  - `leesBoom` bladert per 100 blokken en daalt af in elk blok met `has_children`, behalve `child_page` en `child_database`; de kinderen
    komen in het veld `kinderen` van het blok (`notion-archief/archiveer.mjs:42-48`). Er is geen grens aan de diepte
    (`notion-archief/archiveer.mjs:47`).
  - `tekst` is de uitkomst van `blokkenNaarTekst`; gooit die, dan blijft `tekst` leeg en telt `tel.onvolledig` op
    (`notion-archief/archiveer.mjs:122-123`).
  - Een databaserij herken je aan een ouder van het type `data_source_id` of `database_id` (`notion-archief/archiveer.mjs:124`).
  - Geschreven worden: soort `page`, ouder, titel, `props` (de velden), `blokken` (JSON), `tekst`, `commentaar` (NAR-05), url,
    `gemaakt`, `bewerkt`; `fout` wordt leeg en `gelezen_op` nu (`notion-archief/archiveer.mjs:126-131`).
  - Na de pagina volgen de bestanden (NAR-06) (`notion-archief/archiveer.mjs:133-143`).
  - Telt mee in `tel.paginas` (`notion-archief/archiveer.mjs:132`).
  - Een fout in het lezen van de blokken valt in de afvang van NAR-08 (`notion-archief/archiveer.mjs:144-149`).
- **Gegevens:** schrijft `notion_archief`.
- **Toets:** `notion-archief/toets.mjs:59-65` (titel, alle diepten in `blokken`, kop en diep blok in `tekst`, de ouder van een rij);
  `notion-archief/toets.mjs:44` (een subpagina wordt niet als kind gelezen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesBoom` | `notion-archief/archiveer.mjs:39` |
| Tak pagina | `notion-archief/archiveer.mjs:121` |
| `blokkenNaarTekst` | `learning/kennis.mjs:45` |
