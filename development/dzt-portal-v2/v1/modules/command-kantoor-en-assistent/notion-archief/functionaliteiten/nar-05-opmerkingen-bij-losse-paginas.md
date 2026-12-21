# NAR-05 Opmerkingen bij losse pagina's bewaren

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een losse pagina (geen databaserij) haalt de ronde alle opmerkingen op en bewaart ze onbewerkt in `commentaar`.
- **Stand in v1:** aan; geen flag.
- **Wie:** zie NAR-01.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `leesCommentaar` (`notion-archief/archiveer.mjs:74-83`) met `GET /v1/comments?block_id=<id>` bij Notion;
  aangeroepen op `notion-archief/archiveer.mjs:125`.
- **Regels:**
  - Alleen als de ouder geen `data_source_id` of `database_id` is (`notion-archief/archiveer.mjs:124-125`). De reden staat in het
    commentaar: databaserijen zijn er duizenden en ze hebben er geen (`notion-archief/archiveer.mjs:8`) `[alleen documentatie]` voor de
    reden.
  - Bladeren per 100 (`notion-archief/archiveer.mjs:78-81`).
  - Mislukt het lezen, dan wordt `commentaar` leeg (`NULL`), telt `tel.onvolledig` op en gaat de pagina gewoon door; er komt niets in
    `fout` (`notion-archief/archiveer.mjs:125`, `notion-archief/archiveer.mjs:130`).
- **Gegevens:** schrijft `notion_archief.commentaar`.
- **Toets:** `notion-archief/toets.mjs:39`, `notion-archief/toets.mjs:63`, `notion-archief/toets.mjs:65-66`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesCommentaar` | `notion-archief/archiveer.mjs:74` |
